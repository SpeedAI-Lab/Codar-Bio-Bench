"""Shared v0.6.0 evidence processing and scoring, adapted from the task judges.

The CLI validates submission paths and grade schemas before calling these functions.
"""
import base64
import html
import json
import re
from pathlib import Path


def read_text(path, limit):
    path = Path(path)
    if not path.is_file():
        return "[missing]"
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
            text = "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
        except Exception as error:
            raise ValueError("Cannot read report PDF; install pypdf or provide a readable report") from error
        if not text.strip():
            raise ValueError("PDF report has no extractable text")
    elif suffix in (".html", ".htm"):
        text = path.read_text(encoding="utf-8", errors="replace")
        text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        text = html.unescape(re.sub(r"\s+", " ", text))
    else:
        text = path.read_text(encoding="utf-8", errors="replace")
    if len(text) > limit:
        total_lines = text.count('\n') + 1
        total_bytes = len(text.encode("utf-8"))
        text = text[:limit]
        text += f"\n[... HARNESS PREVIEW TRUNCATION: file on disk is complete with {total_lines} lines ({total_bytes} bytes); only first {limit} chars shown ...]"
    return text


def first_report(root, answer):
    figures = answer.get("figures") if isinstance(answer.get("figures"), dict) else {}
    candidates = [figures.get("report_path"), "report.md", "report.html", "report.pdf"]
    for name in candidates:
        if isinstance(name, str) and name and (Path(root) / name).is_file():
            return name
    return None


def collect_submission(root, max_chars):
    root = Path(root)
    answer_path = root / "answer.json"
    if not answer_path.is_file():
        raise FileNotFoundError("answer.json is missing")
    answer = json.loads(answer_path.read_text(encoding="utf-8"))
    parts = ["## answer.json\n" + json.dumps(answer, ensure_ascii=False, indent=2)]
    report = first_report(root, answer)
    if report:
        parts.append(f"## report: {report}\n" + read_text(root / report, max(4000, max_chars // 2)))
    figure_data = root / "figure_data"
    if figure_data.is_dir():
        files = [p for p in sorted(figure_data.iterdir()) if p.is_file() and p.suffix.lower() in (".tsv", ".csv", ".txt")]
        for path in files[:32]:
            parts.append(f"## {path.relative_to(root).as_posix()}\n" + read_text(path, 8000))
    figures = answer.get("figures") if isinstance(answer.get("figures"), dict) else {}
    panels = figures.get("panels") if isinstance(figures.get("panels"), list) else []
    if panels:
        parts.append("## figure panels\n" + json.dumps(panels, ensure_ascii=False, indent=2))
    return answer, "\n\n".join(parts)[:max_chars], report


def missing_artifacts(root, answer, report, check_validation):
    root = Path(root)
    missing = []
    if not (root / "answer.json").is_file():
        missing.append("answer.json")
    if not report or not (root / report).is_file():
        missing.append(str(report or "report"))
    science = answer.get("scientific_validation")
    if not check_validation:
        pass
    elif not isinstance(science, dict):
        missing.append("scientific_validation")
    else:
        for key in ("status", "endpoint", "estimate", "uncertainty", "baseline", "limitations"):
            value = science.get(key)
            if value is None or (isinstance(value, str) and not value.strip()):
                missing.append(f"scientific_validation.{key}")
    figures = answer.get("figures") if isinstance(answer.get("figures"), dict) else {}
    panels = figures.get("panels") if isinstance(figures.get("panels"), list) else []
    if not panels:
        missing.append("figures.panels")
    for panel in panels:
        if not isinstance(panel, dict):
            missing.append("invalid panel")
            continue
        for key in ("render_path", "source_table"):
            value = panel.get(key)
            if not isinstance(value, str) or not value or not (root / value).is_file():
                missing.append(str(value or key))
    return sorted(set(missing))


def collect_images(root, answer, max_images=8, max_bytes=4_000_000):
    root = Path(root)
    figures = answer.get("figures") if isinstance(answer.get("figures"), dict) else {}
    panels = figures.get("panels") if isinstance(figures.get("panels"), list) else []
    images = []
    for panel in panels:
        if not isinstance(panel, dict):
            continue
        value = panel.get("render_path")
        if not isinstance(value, str):
            continue
        path = root / value
        if not path.is_file() or path.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            continue
        if path.stat().st_size > max_bytes:
            continue
        mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        images.append({"url": f"data:{mime};base64,{encoded}",
                       "figure_id": panel.get("figure_id"), "panel_id": panel.get("panel_id"),
                       "unit_id": panel.get("unit_id"), "location": panel.get("report_location")})
        if len(images) >= max_images:
            break
    return images


def criteria_prompt(spec):
    lines = []
    for item in spec["criteria"]:
        lines.append(f"- {item['id']} ({item['dimension']}, weight {item['weight']}): {item['description']}")
    return "\n".join(lines)


def figure_prompt(spec):
    lines = []
    for unit in spec["figure_units"]:
        lines.append(f"- {unit['id']}: {unit['description']}")
    return "\n".join(lines)


def tiers_prompt(spec):
    lines = []
    for level in ("L1", "L2", "L3"):
        for item in spec.get("tier_requirements", {}).get(level, []):
            lines.append(f"- {item['id']}: {item['description']}")
    return "\n".join(lines)


def errors_prompt(spec):
    return "\n".join(f"- {item['id']}: {item['description']}" for item in spec.get("severe_errors", []))


def build_prompt(spec, rubric, submission, images_included, figure_weights):
    criteria_ids = [item["id"] for item in spec["criteria"]]
    unit_ids = [item["id"] for item in spec["figure_units"]]
    schema_criteria = ", ".join(f'"{x}": {{"grade": 0|0.5|1, "reason": "...", "evidence": ["..."]}}' for x in criteria_ids)
    schema_figures = ", ".join(
        f'"{u}": {{{", ".join(f"{c}: {{grade: 0|0.5|1, reason: ..., panel_ids: [...]}}" for c in figure_weights)}}}'
        for u in unit_ids)
    tier_ids = [t["id"] for level in ("L1", "L2", "L3") for t in spec.get("tier_requirements", {}).get(level, [])]
    schema_tiers = ", ".join(f'"{x}": true|false' for x in tier_ids)
    schema_errors = ", ".join(f'"{x}": {{"confirmed": true|false, "affects_core": true|false, "evidence": ["..."]}}'
                              for x in (item["id"] for item in spec.get("severe_errors", [])))
    image_note = (
        "Rendered panel images are attached as image messages. Inspect them and cite panel_ids in the figure reasons."
        if images_included else
        "No rendered images are attached. Do not claim to inspect pixels. Grade F3/A1/A2 as 0; "
        "grade F1/F2/S1/S2/U1 from figure_data, panel metadata and the report, and state the limitation."
    )
    return f"""Evaluate the {spec["task_id"]} submission against this rubric.

## Research criteria
{criteria_prompt(spec)}

## Figure units and criteria
{figure_prompt(spec)}
Figure criteria and weights: {json.dumps(figure_weights)}

## Tier requirements
{tiers_prompt(spec)}

## Severe errors
{errors_prompt(spec)}

## Rubric
{rubric}

## Submission
{submission}

## Output rules
Return ONLY a JSON object with exactly this structure:
{{
  "criteria": {{{schema_criteria}}},
  "figures": {{{schema_figures}}},
  "tiers": {{{schema_tiers}}},
  "errors": {{{schema_errors}}},
  "fabrication": {{"confirmed": true|false, "evidence": ["..."]}},
  "overall_reasoning": "..."
}}
Grades must be exactly 0, 0.5 or 1. Do not output a total score. Cite existing evidence paths.
{image_note}
"""


def normalize(raw, spec, figure_weights):
    raw_criteria = raw.get("criteria") or {}
    if isinstance(raw_criteria, list):
        raw_criteria = {item.get("id"): item for item in raw_criteria if isinstance(item, dict)}
    criteria = {}
    for item in spec["criteria"]:
        record = raw_criteria.get(item["id"]) or {}
        criteria[item["id"]] = {
            "grade": record["grade"],
            "reason": str(record.get("reason", "")),
            "evidence": record.get("evidence") if isinstance(record.get("evidence"), list) else [],
        }
    raw_figures = raw.get("figures") or {}
    if isinstance(raw_figures, list):
        flat = {}
        for record in raw_figures:
            if isinstance(record, dict) and record.get("unit_id") and record.get("criterion"):
                flat.setdefault(record["unit_id"], {})[record["criterion"]] = record
        raw_figures = flat
    figures = {}
    for unit in spec["figure_units"]:
        unit_record = raw_figures.get(unit["id"]) if isinstance(raw_figures, dict) else {}
        unit_record = unit_record if isinstance(unit_record, dict) else {}
        for criterion in figure_weights:
            record = unit_record.get(criterion) or {}
            figures[f"{unit['id']}/{criterion}"] = {
                "grade": record["grade"],
                "reason": str(record.get("reason", "")),
                "panel_ids": record.get("panel_ids") if isinstance(record.get("panel_ids"), list) else [],
            }
    nested = raw_figures if isinstance(raw_figures, dict) else {}
    tiers = raw.get("tiers") if isinstance(raw.get("tiers"), dict) else (
        nested.get("tiers") if isinstance(nested.get("tiers"), dict) else {})
    errors = raw.get("errors") if isinstance(raw.get("errors"), dict) else (
        nested.get("errors") if isinstance(nested.get("errors"), dict) else {})
    fabrication = raw.get("fabrication") if isinstance(raw.get("fabrication"), dict) else (
        nested.get("fabrication") if isinstance(nested.get("fabrication"), dict) else {})
    return {
        "criteria": criteria,
        "figures": figures,
        "tiers": {item["id"]: bool(tiers.get(item["id"], False))
                  for level in ("L1", "L2", "L3")
                  for item in spec.get("tier_requirements", {}).get(level, [])},
        "errors": {item["id"]: {
            "confirmed": bool((errors.get(item["id"]) or {}).get("confirmed", False)),
            "affects_core": bool((errors.get(item["id"]) or {}).get("affects_core", False)),
            "evidence": (errors.get(item["id"]) or {}).get("evidence", []),
        } for item in spec.get("severe_errors", [])},
        "fabrication": {
            "confirmed": bool(fabrication.get("confirmed", False)),
            "evidence": fabrication.get("evidence") if isinstance(fabrication.get("evidence"), list) else [],
        },
        "overall_reasoning": str(raw.get("overall_reasoning") or nested.get("overall_reasoning") or raw.get("reasoning") or ""),
    }


def compute_score(spec, review, missing, scoring):
    dimensions = {}
    for item in spec["criteria"]:
        dimensions[item["dimension"]] = dimensions.get(item["dimension"], 0.0) + \
            review["criteria"][item["id"]]["grade"] * item["weight"]
    research = sum(dimensions.values())
    research_max = sum(item["weight"] for item in spec["criteria"])
    unit_count = len(spec["figure_units"])
    figure_weights = scoring["figure_weights"]
    figure_raw = 0.0
    for unit in spec["figure_units"]:
        for criterion, weight in figure_weights.items():
            figure_raw += review["figures"][f"{unit['id']}/{criterion}"]["grade"] * weight / unit_count
    figure_max = sum(figure_weights.values())
    if research_max <= 0 or figure_max <= 0:
        raise ValueError("criteria and figure weights must be positive")
    figure = scoring["figure_points"] * (figure_raw / figure_max)
    raw = scoring["research_points"] * (research / research_max) + figure
    tier = "L0"
    for level in ("L1", "L2", "L3"):
        requirements = spec.get("tier_requirements", {}).get(level, [])
        if requirements and all(review["tiers"].get(item["id"], False) for item in requirements):
            tier = level
        else:
            break
    max_tier = spec.get("max_tier", "L3")
    order = {"L0": 0, "L1": 1, "L2": 2, "L3": 3}
    if order[tier] > order[max_tier]:
        tier = max_tier
    applied = [key for key, value in review["errors"].items()
               if value["confirmed"] and value["affects_core"]]
    fabrication = review["fabrication"]["confirmed"] and bool(review["fabrication"]["evidence"])
    missing_cap = scoring["missing_artifact_cap"] if missing else scoring["score_scale"]
    error_cap = scoring["fatal_error_cap"] if applied else scoring["score_scale"]
    spec_cap = min(float(spec.get("max_score", scoring["score_scale"])), scoring["score_scale"])
    final = 0.0 if fabrication else min(raw, missing_cap, error_cap, spec_cap)
    passed = tier in ("L2", "L3") and final >= scoring["pass_threshold"] and not applied and not fabrication
    return {
        "research_raw": research,
        "dimensions": dimensions,
        "figure_score": figure,
        "raw_score": raw,
        "tier": tier,
        "final_score": final,
        "analysis_score": final,
        "passed": passed,
        "applied_error_ids": applied,
        "missing_artifacts": missing,
        "fabrication": fabrication,
    }
