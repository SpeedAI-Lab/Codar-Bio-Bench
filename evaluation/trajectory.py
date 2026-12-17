#!/usr/bin/env python3
"""Generic LLM judge for one agent trajectory.

Run from the repository root. See docs/evaluation.md for CLI examples.
Configuration precedence: CLI > environment > --config JSON.  The config JSON
may contain model, base_url, api_key, timeout_seconds, max_tokens and
max_input_tokens.  The API key is never printed.
"""

from __future__ import annotations

import argparse
import bisect
import concurrent.futures  # kept out of the normal path; useful for importers
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SCHEMA_VERSION = "trajectory-judge-v1"
DEFAULT_RUBRIC = Path(__file__).with_name("trajectory_RUBRIC.md")
CHARS_PER_TOKEN = 3.37
DEFAULT_MAX_INPUT_TOKENS = 200_000
DEFAULT_MAX_OUTPUT_TOKENS = 16_000
DEFAULT_TIMEOUT = 900
TRUNCATION_FRACTIONS = (1.0, 0.6, 0.4, 0.25)

# The current benchmark rubric uses these IDs.  A newer rubric can still be
# used with non-standard IDs; the fallback key is the lower-cased ID.
DEFAULT_KEYS = {
    "P1": "planning",
    "T1": "tool_use",
    "E1": "error_handling",
    "R1": "redundancy",
    "V1": "evidence",
    "F1": "efficiency",
}

ERROR_PATTERNS = [
    r"Traceback \(most recent call last\)",
    r"\b[A-Za-z_]*(?:Error|Exception)\b\s*:",
    r"\berror\s*:",
    r"\bERROR\b",
    r"exit code [1-9]\d*",
    r"command not found",
    r"No such file or directory",
    r"Permission denied",
    r"\bFailed\b",
    r"\bInvalid\b",
]
ERROR_RE = re.compile("|".join(ERROR_PATTERNS))
RUBRIC_BLOCK_RE = re.compile(
    r"<!--\s*TRAJECTORY:BEGIN\s*-->(.*?)<!--\s*TRAJECTORY:END\s*-->",
    re.S | re.I,
)
TABLE_ID_RE = re.compile(r"^[A-Z]\d+$")


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def clip(text: object, limit: int) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()[:limit]


def estimate_tokens(text: str) -> int:
    return int(math.ceil(len(text) / CHARS_PER_TOKEN))


# --------------------------------------------------------------------------- rubric

def load_rubric(path: Path) -> tuple[str, list[dict], dict[str, float], str]:
    """Return (rubric body, dimension rows, weights, sha256)."""
    if not path.is_file():
        raise ValueError(f"rubric not found: {path}")
    text = read_text(path)
    match = RUBRIC_BLOCK_RE.search(text)
    if not match:
        raise ValueError(
            "rubric must contain <!-- TRAJECTORY:BEGIN --> ... "
            "<!-- TRAJECTORY:END -->"
        )
    body = match.group(1).strip()
    rows: list[dict] = []
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 3 or not TABLE_ID_RE.fullmatch(cells[0]):
            continue
        weight_text = re.sub(r"[^0-9.]", "", cells[1])
        if not weight_text:
            continue
        try:
            weight = float(weight_text)
        except ValueError:
            continue
        if weight <= 0:
            continue
        rows.append({
            "id": cells[0],
            "weight": weight,
            "full": cells[2] if len(cells) > 2 else "",
            "partial": cells[3] if len(cells) > 3 else "",
            "none": cells[4] if len(cells) > 4 else "",
        })
    if not rows:
        raise ValueError("no dimension rows found in the TRAJECTORY rubric block")

    # Prefer an explicit "P1 `planning`" or "planning (P1)" mapping.
    id_to_key: dict[str, str] = dict(DEFAULT_KEYS)
    for ident, key in re.findall(r"([A-Z]\d+)\s*`?([a-z][a-z_]*)`?", body):
        id_to_key.setdefault(ident, key)
    for key, ident in re.findall(r"`?([a-z][a-z_]*)`?\s*\(([A-Z]\d+)\)", body):
        id_to_key.setdefault(ident, key)

    seen: set[str] = set()
    for row in rows:
        base_key = id_to_key.get(row["id"], row["id"].lower())
        key = base_key
        suffix = 2
        while key in seen:
            key = f"{base_key}_{suffix}"
            suffix += 1
        seen.add(key)
        row["key"] = key
    weights = {row["key"]: row["weight"] for row in rows}
    if abs(sum(weights.values()) - 100.0) > 1e-6:
        raise ValueError(
            f"rubric weights must sum to 100, got {sum(weights.values()):g}"
        )
    return body, rows, weights, hashlib.sha256(text.encode("utf-8")).hexdigest()


def verdict_for(total: float) -> str:
    if total >= 85:
        return "sound"
    if total >= 70:
        return "mostly_sound"
    if total >= 55:
        return "questionable"
    return "unsound"


# --------------------------------------------------------------------------- trace

def line_index(text: str) -> list[int]:
    positions = [0]
    pos = text.find("\n")
    while pos >= 0:
        positions.append(pos + 1)
        pos = text.find("\n", pos + 1)
    return positions


def line_at(positions: list[int], offset: int) -> int:
    return bisect.bisect_right(positions, offset)


def compute_stats(trace: str) -> dict:
    blocks = re.findall(r"<execute>(.*?)</execute>", trace, re.S)
    normalised = [re.sub(r"\s+", " ", block).strip() for block in blocks]
    error_lines = [
        number + 1
        for number, line in enumerate(trace.splitlines())
        if ERROR_RE.search(line)
    ]
    return {
        "lines": trace.count("\n") + (0 if trace.endswith("\n") else 1),
        "chars": len(trace),
        "execute_blocks": len(blocks),
        "duplicate_blocks": len(normalised) - len(set(normalised)),
        "error_lines": len(error_lines),
        "error_line_samples": error_lines[:12],
        "max_block_chars": max((len(block) for block in blocks), default=0),
    }


def truncate(trace: str, budget_chars: int) -> tuple[str, int]:
    if len(trace) <= budget_chars:
        return trace, 0
    head = int(budget_chars * 0.55)
    tail = max(0, budget_chars - head)
    omitted = len(trace) - head - tail
    marker = (
        f"\n\n[... trace middle omitted: {omitted} characters; "
        "the context budget was exceeded; the beginning and end are shown ...]\n\n"
    )
    return trace[:head] + marker + trace[-tail:], omitted


def stats_block(stats: dict, truncated: bool, omitted: int) -> str:
    return "\n".join([
        f"- lines: {stats['lines']}; characters: {stats['chars']}",
        f"- <execute> blocks: {stats['execute_blocks']}; "
        f"exact duplicate blocks: {stats['duplicate_blocks']}",
        f"- lines matching error patterns: {stats['error_lines']}"
        + (f"; sample line numbers: {stats['error_line_samples']}"
           if stats["error_line_samples"] else ""),
        f"- largest block: {stats['max_block_chars']} characters",
        f"- trace truncated for this request: "
        f"{'yes, omitted ' + str(omitted) + ' characters' if truncated else 'no'}",
    ])


class TraceMatcher:
    """Find a quote in the original trace, tolerating whitespace and case."""

    def __init__(self, trace: str):
        self.trace = trace
        self.positions = line_index(trace)
        self._normalised: str | None = None
        self._map: list[int] | None = None

    @staticmethod
    def _normalise(text: str) -> tuple[str, list[int]]:
        output: list[str] = []
        positions: list[int] = []
        previous_space = False
        for offset, char in enumerate(text):
            if char.isspace():
                if not previous_space:
                    output.append(" ")
                    positions.append(offset)
                    previous_space = True
            else:
                output.append(char.lower() if char.isalpha() else char)
                positions.append(offset)
                previous_space = False
        return "".join(output), positions

    def _normalised_trace(self) -> tuple[str, list[int]]:
        if self._normalised is None or self._map is None:
            self._normalised, self._map = self._normalise(self.trace)
        return self._normalised, self._map

    def find(self, quote: str) -> tuple[int | None, str]:
        quote = (quote or "").strip()
        if not quote:
            return None, "empty"
        position = self.trace.find(quote)
        if position >= 0:
            return position, "exact"
        normalised_quote, _ = self._normalise(quote)
        normalised_trace, mapping = self._normalised_trace()
        hit = normalised_trace.find(normalised_quote)
        if hit >= 0:
            return mapping[hit], "normalised"
        if len(normalised_quote) > 40:
            hit = normalised_trace.find(normalised_quote[:40])
            if hit >= 0:
                return mapping[hit], "prefix"
        return None, "missing"

    def line(self, offset: int) -> int:
        return line_at(self.positions, offset)


# --------------------------------------------------------------------------- prompt

def schema_for(rows: list[dict]) -> dict:
    dimensions = {}
    for row in rows:
        dimensions[row["key"]] = {
            "score": 0,
            "reason": "中文理由",
            "evidence": [
                {"quote": "逐字引用（<=240字符）", "line_hint": 123}
            ],
        }
    return {
        "dimensions": dimensions,
        "issues": [
            {
                "type": "ignored_error|repeated_work|wrong_assumption|"
                        "hardcoded_value|unsupported_claim|wasted_effort|other",
                "severity": "high|medium|low",
                "quote": "逐字引用",
                "line_hint": 123,
                "description": "中文说明",
            }
        ],
        "summary": "3-6 句中文总结",
    }


def build_prompt(
    task_name: str,
    instruction: str,
    rubric_body: str,
    rows: list[dict],
    weights: dict[str, float],
    trace: str,
    stats: dict,
    budget_chars: int | None,
) -> tuple[str, dict]:
    content = trace
    omitted = 0
    truncated = False
    if budget_chars is not None and len(trace) > budget_chars:
        content, omitted = truncate(trace, budget_chars)
        truncated = True
    task_excerpt = instruction[:12000]
    if len(instruction) > len(task_excerpt):
        task_excerpt += "\n[... remainder of task instruction omitted ...]"
    dimension_lines = "\n".join(
        f"- {row['key']} ({row['id']}, weight {row['weight']:g}): "
        f"full={row['full'] or 'see rubric'}"
        for row in rows
    )
    prompt = f"""# Trajectory evaluation: {task_name}

## Task instruction (what the agent was asked to do)

{task_excerpt or "(no instruction file was supplied)"}

## Authoritative trajectory rubric

{rubric_body}

## Dimensions to report

{dimension_lines}

Each score must be exactly 0, 5, or 10. Use 10 for full credit, 5 for
localized incompleteness with a defensible core, and 0 for absent,
unverifiable, or contradicted evidence. A score above 0 requires at least one
verbatim quote from the trace; the program will set it to 0 if no quote can be
verified. Do not invent a total score: the program computes
sum(weight * score / 10).

## Trace statistics (for reference only; read the trace itself)

{stats_block(stats, truncated, omitted)}

## Complete trajectory

<trajectory>
{content}
</trajectory>

## Output format (return one JSON object and nothing else)

{schema_for(rows)}

Write "reason", "summary", and "description" in Simplified Chinese; keep
technical terms, code, paths and identifiers in their original form. Copy each
"quote" verbatim from the trajectory, at most 240 characters and preferably one
line. Report concrete defects in "issues", each with a verbatim quote.
"""
    return prompt, {
        "truncated": truncated,
        "omitted_chars": omitted,
        "trace_chars": len(content),
        "prompt_chars": len(prompt),
        "estimated_input_tokens": estimate_tokens(prompt),
    }


# --------------------------------------------------------------------------- API

class ContextOverflow(Exception):
    """The request was rejected because the model context was too small."""


def call_model(
    system_prompt: str,
    prompt: str,
    model: str,
    base_url: str,
    api_key: str,
    timeout: int,
    max_tokens: int,
) -> tuple[str, dict]:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
        "max_tokens": max_tokens,
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + api_key,
    }
    last_error: str | None = None
    # First ask for strict JSON mode; some gateways reject response_format.
    for use_json_format in (True, False):
        body = dict(payload)
        if use_json_format:
            body["response_format"] = {"type": "json_object"}
        for attempt in range(3):
            request = urllib.request.Request(
                url,
                data=json.dumps(body).encode("utf-8"),
                headers=headers,
                method="POST",
            )
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    raw = response.read().decode("utf-8", errors="replace")
                data = json.loads(raw)
                return data["choices"][0]["message"]["content"], data.get("usage", {})
            except urllib.error.HTTPError as error:
                detail = error.read().decode("utf-8", errors="replace")
                lowered = detail.lower()
                if error.code in (400, 413, 422) and any(
                    marker in lowered
                    for marker in ("context", "too long", "too many token",
                                   "maximum", "length")
                ):
                    raise ContextOverflow(detail[:800])
                last_error = f"HTTP {error.code}: {detail[:1200]}"
                if error.code in (400, 404, 422) and use_json_format:
                    break
                if error.code in (429, 500, 502, 503, 504) and attempt < 2:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise RuntimeError(last_error)
            except (urllib.error.URLError, TimeoutError, OSError,
                    KeyError, json.JSONDecodeError) as error:
                last_error = f"{type(error).__name__}: {error}"
                if attempt < 2:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise RuntimeError(last_error)
    raise RuntimeError(last_error or "model call failed")


def parse_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    start = text.find("{")
    if start < 0:
        raise ValueError("no JSON object in model response")
    depth = 0
    in_string = False
    escaped = False
    end = None
    for offset, char in enumerate(text[start:], start):
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                end = offset + 1
                break
    if end is None:
        raise ValueError("unbalanced JSON object")
    return json.loads(text[start:end])


# --------------------------------------------------------------------------- scoring

def as_score(value: object) -> tuple[float, bool]:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return 0.0, True
    if number in (0.0, 5.0, 10.0):
        return number, False
    return 0.0, True


def normalise_response(raw: dict, rows: list[dict], trace: str) -> tuple[dict, int, list[str]]:
    """Normalise scores, verify quotes, and compute the weighted total."""
    raw_dimensions = raw.get("dimensions") if isinstance(raw, dict) else {}
    if isinstance(raw_dimensions, list):
        converted = {}
        for item in raw_dimensions:
            if not isinstance(item, dict):
                continue
            key = item.get("key") or item.get("id")
            if key:
                converted[str(key)] = item
        raw_dimensions = converted
    if not isinstance(raw_dimensions, dict):
        raw_dimensions = {}

    matcher = TraceMatcher(trace)
    dimensions: dict[str, dict] = {}
    adjustments: list[str] = []
    unverified = 0
    for row in rows:
        key = row["key"]
        item = raw_dimensions.get(key) or raw_dimensions.get(row["id"]) or {}
        if not isinstance(item, dict):
            item = {}
        score, invalid = as_score(item.get("score", item.get("grade")))
        reason = clip(item.get("reason", ""), 1200)
        evidence = item.get("evidence") or []
        if not isinstance(evidence, list):
            evidence = []
        cleaned_evidence = []
        verified_count = 0
        for entry in evidence:
            if not isinstance(entry, dict) or not entry.get("quote"):
                continue
            quote = clip(entry.get("quote"), 240)
            position, matched = matcher.find(quote)
            event = {
                "quote": quote,
                "line_hint": entry.get("line_hint"),
            }
            if position is not None:
                event["line"] = matcher.line(position)
                event["verified"] = True
                verified_count += 1
                if matched != "exact":
                    event["match"] = matched
            else:
                event["verified"] = False
                unverified += 1
            cleaned_evidence.append(event)
        if invalid:
            adjustments.append(f"{key}: score was not 0/5/10; coerced to 0")
        if score > 0 and verified_count == 0:
            adjustments.append(
                f"{key}: no verified quote; score {score:g} coerced to 0"
            )
            score = 0.0
        dimensions[key] = {
            "id": row["id"],
            "weight": row["weight"],
            "score": score,
            "weighted": round(row["weight"] * score / 10.0, 2),
            "reason": reason,
            "evidence": cleaned_evidence,
        }

    issues = []
    raw_issues = raw.get("issues") if isinstance(raw, dict) else []
    if not isinstance(raw_issues, list):
        raw_issues = []
    for item in raw_issues:
        if not isinstance(item, dict) or not item.get("quote"):
            continue
        quote = clip(item.get("quote"), 240)
        position, _matched = matcher.find(quote)
        issue = {
            "type": clip(item.get("type", "other"), 80),
            "severity": clip(item.get("severity", "medium"), 20),
            "quote": quote,
            "line_hint": item.get("line_hint"),
            "description": clip(item.get("description", ""), 800),
        }
        if position is not None:
            issue["line"] = matcher.line(position)
            issue["verified"] = True
        else:
            issue["verified"] = False
            unverified += 1
        issues.append(issue)

    total = round(sum(entry["weighted"] for entry in dimensions.values()), 2)
    return {
        "dimensions": dimensions,
        "issues": issues,
        "total": total,
        "verdict": verdict_for(total),
        "unverified_quotes": unverified,
        "adjustments": adjustments,
        "summary": clip(raw.get("summary", "") if isinstance(raw, dict) else "", 1500),
    }, unverified, adjustments


# --------------------------------------------------------------------------- main

def positive_int(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def load_config(path: str | None) -> dict:
    if not path:
        return {}
    config_path = Path(path)
    if not config_path.is_file():
        raise ValueError(f"config not found: {config_path}")
    value = json.loads(read_text(config_path))
    if not isinstance(value, dict):
        raise ValueError("config must be a JSON object")
    return value


def pick(cli_value, env_names: tuple[str, ...], config: dict, key: str, default=None):
    if cli_value is not None:
        return cli_value
    for name in env_names:
        value = os.environ.get(name)
        if value:
            return value
    value = config.get(key)
    return value if value is not None else default


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generic LLM judge for a scientific-agent trajectory."
    )
    parser.add_argument("--task-dir", help="task directory containing instruction.md")
    parser.add_argument("--task-id", help="display name; defaults to task directory name")
    parser.add_argument("--trajectory", required=True, help="trace file to judge")
    parser.add_argument("--instruction", help="override the task instruction path")
    parser.add_argument("--rubric", default=str(DEFAULT_RUBRIC), help="trajectory rubric")
    parser.add_argument("--out-dir", help="output directory")
    parser.add_argument("--output", help="evaluation JSON path")
    parser.add_argument("--config", help="optional JSON with model/base_url/api_key")
    parser.add_argument("--model", help="model name")
    parser.add_argument("--base-url", help="OpenAI-compatible base URL")
    parser.add_argument("--api-key", help="API key; may also use OPENAI_API_KEY")
    parser.add_argument("--timeout", type=positive_int, help="request timeout in seconds")
    parser.add_argument("--max-output-tokens", type=positive_int,
                        help="model output token limit")
    parser.add_argument("--max-input-tokens", type=positive_int,
                        help="input budget before trace truncation")
    parser.add_argument("--dry-run", action="store_true",
                        help="render prompt and write files without calling the model")
    args = parser.parse_args()

    trace_path = Path(args.trajectory).expanduser().resolve()
    if not trace_path.is_file():
        print(f"trace not found: {trace_path}", file=sys.stderr)
        return 2

    task_dir = Path(args.task_dir).expanduser().resolve() if args.task_dir else None
    task_name = args.task_id or (task_dir.name if task_dir else trace_path.parent.name)
    instruction_path = Path(args.instruction).expanduser().resolve() if args.instruction else (
        task_dir / "instruction.md" if task_dir else None
    )
    instruction = read_text(instruction_path) if instruction_path and instruction_path.is_file() else ""

    rubric_path = Path(args.rubric).expanduser().resolve()
    try:
        rubric_body, rows, weights, rubric_hash = load_rubric(rubric_path)
    except ValueError as error:
        print(f"rubric error: {error}", file=sys.stderr)
        return 2

    config = {}
    if args.config:
        try:
            config = load_config(args.config)
        except (OSError, ValueError, json.JSONDecodeError) as error:
            print(f"config error: {error}", file=sys.stderr)
            return 2

    model = pick(args.model, ("MODEL_NAME",), config, "model")
    base_url = pick(args.base_url, ("OPENAI_BASE_URL",), config, "base_url")
    api_key = pick(args.api_key, ("OPENAI_API_KEY",), config, "api_key")
    timeout = int(pick(args.timeout, ("JUDGE_TIMEOUT",), config, "timeout_seconds", DEFAULT_TIMEOUT))
    max_output = int(pick(args.max_output_tokens, ("JUDGE_MAX_TOKENS",), config,
                          "max_tokens", DEFAULT_MAX_OUTPUT_TOKENS))
    max_input = int(pick(args.max_input_tokens, ("TRAJECTORY_MAX_TOKENS",), config,
                         "max_input_tokens", DEFAULT_MAX_INPUT_TOKENS))

    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else (
        (task_dir / "trajectory_judge") if task_dir else (trace_path.parent / "trajectory_judge")
    )
    output_path = Path(args.output).expanduser().resolve() if args.output else (out_dir / "evaluation.json")
    out_dir = output_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    trace = read_text(trace_path)
    stats = compute_stats(trace)
    trace_meta = {
        "path": str(trace_path),
        "bytes": trace_path.stat().st_size,
        "sha256": sha256(trace_path),
        "lines": stats["lines"],
        "chars": stats["chars"],
    }
    system_prompt = (
        "You are a strict evaluator of an autonomous agent's execution trace on a "
        "scientific data-analysis benchmark. Judge only the recorded process: "
        "planning, tool and code use, error recovery, redundancy, evidence grounding "
        "and efficiency. Do not judge whether the scientific conclusion is true in "
        "the real world and do not use outside knowledge. Every score must be "
        "exactly 0, 5, or 10 and must be supported by a verbatim quote from the trace. "
        "If no verbatim quote can be verified, the dimension scores 0. Return one "
        "JSON object and nothing else."
    )
    (out_dir / "system.txt").write_text(system_prompt, encoding="utf-8")
    (out_dir / "rubric.md").write_text(rubric_body, encoding="utf-8")

    attempts: list[str] = []
    last_prompt: str | None = None
    last_meta: dict | None = None
    for fraction in TRUNCATION_FRACTIONS:
        budget = int(max_input * CHARS_PER_TOKEN * fraction)
        prompt, meta = build_prompt(
            task_name, instruction, rubric_body, rows, weights, trace, stats, budget
        )
        last_prompt, last_meta = prompt, meta
        (out_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
        if args.dry_run:
            record = {
                "schema_version": SCHEMA_VERSION,
                "task": task_name,
                "status": "dry_run",
                "rubric": {"path": str(rubric_path), "sha256": rubric_hash,
                           "weights": weights},
                "task_prompt_path": str(instruction_path) if instruction_path else None,
                "trace": {**trace_meta, **meta},
                "prompt_path": str(out_dir / "prompt.txt"),
                "dimensions": {},
                "total": None,
                "verdict": None,
            }
            write_json(output_path, record)
            print(f"{task_name}: dry-run prompt {len(prompt):,} chars "
                  f"(~{meta['estimated_input_tokens']:,} tokens); {out_dir}")
            return 0
        if not model or not base_url or not api_key:
            print("missing model, base_url or api_key for a real API call; use --dry-run "
                  "or provide --config/--model/--base-url/--api-key", file=sys.stderr)
            return 2
        try:
            content, usage = call_model(
                system_prompt, prompt, model, base_url, api_key, timeout, max_output
            )
        except ContextOverflow as error:
            attempts.append(f"context overflow at fraction {fraction}: {error}")
            continue
        except RuntimeError as error:
            attempts.append(str(error))
            record = {
                "schema_version": SCHEMA_VERSION,
                "task": task_name,
                "status": "error",
                "rubric": {"path": str(rubric_path), "sha256": rubric_hash,
                           "weights": weights},
                "task_prompt_path": str(instruction_path) if instruction_path else None,
                "trace": {**trace_meta, **meta},
                "prompt_path": str(out_dir / "prompt.txt"),
                "error": str(error),
                "attempts": attempts,
            }
            write_json(output_path, record)
            print(f"{task_name}: model error: {error}", file=sys.stderr)
            return 1
        (out_dir / "response.txt").write_text(content, encoding="utf-8")
        try:
            parsed = parse_json(content)
        except (ValueError, json.JSONDecodeError) as error:
            record = {
                "schema_version": SCHEMA_VERSION,
                "task": task_name,
                "status": "invalid",
                "rubric": {"path": str(rubric_path), "sha256": rubric_hash,
                           "weights": weights},
                "trace": {**trace_meta, **meta},
                "prompt_path": str(out_dir / "prompt.txt"),
                "response_path": str(out_dir / "response.txt"),
                "error": f"unparsable JSON: {error}",
                "attempts": attempts,
            }
            write_json(output_path, record)
            print(f"{task_name}: invalid JSON response", file=sys.stderr)
            return 1
        normalised, unverified, adjustments = normalise_response(parsed, rows, trace)
        record = {
            "schema_version": SCHEMA_VERSION,
            "task": task_name,
            "model": model,
            "generated_at": now_iso(),
            "status": "scored",
            "rubric": {"path": str(rubric_path), "sha256": rubric_hash,
                       "weights": weights},
            "task_prompt_path": str(instruction_path) if instruction_path else None,
            "trace": {**trace_meta, **meta},
            "prompt_path": str(out_dir / "prompt.txt"),
            "response_path": str(out_dir / "response.txt"),
            "dimensions": normalised["dimensions"],
            "issues": normalised["issues"],
            "summary": normalised["summary"],
            "total": normalised["total"],
            "verdict": normalised["verdict"],
            "unverified_quotes": normalised["unverified_quotes"],
            "adjustments": normalised["adjustments"],
            "usage": usage,
            "attempts": attempts,
        }
        write_json(output_path, record)
        print(f"{task_name}: {record['total']:.1f} ({record['verdict']}) "
              f"unverified_quotes={record['unverified_quotes']} -> {output_path}")
        return 0

    record = {
        "schema_version": SCHEMA_VERSION,
        "task": task_name,
        "status": "error",
        "error": "all truncation budgets were rejected as context overflow",
        "attempts": attempts,
        "prompt_path": str(out_dir / "prompt.txt"),
    }
    write_json(output_path, record)
    print(f"{task_name}: all context budgets failed", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
