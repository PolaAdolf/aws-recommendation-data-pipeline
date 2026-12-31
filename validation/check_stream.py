"""Validate recommendation records without printing customer-level data."""
import argparse
import json
import math
from pathlib import Path


def read_objects(text):
    """Read concatenated JSON objects and/or NDJSON."""
    decoder = json.JSONDecoder()
    pos = 0
    while pos < len(text):
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos == len(text):
            break
        value, pos = decoder.raw_decode(text, pos)
        if not isinstance(value, dict):
            raise ValueError("Each record must be a JSON object")
        yield value


def is_items(value):
    if not isinstance(value, list) or not value:
        return False
    for item in value:
        if not isinstance(item, dict):
            return False
        score = item.get("score")
        product_id = item.get("id")
        if not isinstance(product_id, str) or not product_id.strip():
            return False
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            return False
        if not math.isfinite(score):
            return False
    return True


def summarize(records):
    total = failed = bad_recs = bad_similar = 0
    for record in records:
        total += 1
        rec_ok = is_items(record.get("recommended_items"))
        similarity = record.get("similar_items")
        sim_ok = (
            isinstance(similarity, dict)
            and isinstance(similarity.get("product_code"), str)
            and bool(similarity["product_code"].strip())
            and is_items(similarity.get("similar_items"))
        )
        bad_recs += not rec_ok
        bad_similar += not sim_ok
        failed += not (rec_ok and sim_ok)
    return {
        "total_records": total,
        "valid_records": total - failed,
        "failed_records": failed,
        "invalid_recommendations": bad_recs,
        "invalid_similarity_results": bad_similar,
        "passed": total > 0 and failed == 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = summarize(read_objects(args.input.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, ValueError) as exc:
        # Avoid echoing payload contents.
        print(json.dumps({"passed": False, "error_type": type(exc).__name__}))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
