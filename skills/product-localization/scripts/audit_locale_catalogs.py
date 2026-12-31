#!/usr/bin/env python3
"""Read-only key and blank-value audit for simple JSON string catalogs."""

import argparse
import json
import re
import sys
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        result[key] = value
    return result


def string_leaves(node, path=()):
    """Use tuple paths so literal periods in keys are not ambiguous."""
    if not isinstance(node, dict):
        raise ValueError("Catalog root must be a JSON object")
    result = {}
    for key, value in node.items():
        child_path = (*path, key)
        if isinstance(value, dict):
            result.update(string_leaves(value, child_path))
        elif isinstance(value, str):
            result[child_path] = value
        else:
            raise ValueError(
                f"Unsupported value at {'.'.join(child_path)}: expected string or object"
            )
    return result


def load_catalog(path: Path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
    return string_leaves(data)


def simple_placeholders(text):
    """Only simple {name} tokens; not a full ICU or printf parser."""
    return sorted(re.findall(r"(?<!\{)\{([A-Za-z_][A-Za-z_0-9]*)\}(?!\})", text))


def audit(source, target, check_placeholders=False):
    shared = source.keys() & target.keys()
    missing = sorted(source.keys() - target.keys())
    extra = sorted(target.keys() - source.keys())
    blanks = sorted(key for key in shared if source[key].strip() and not target[key].strip())
    same_text = sorted(key for key in shared if source[key].strip() and source[key] == target[key])
    mismatches = sorted(
        key for key in shared
        if check_placeholders and simple_placeholders(source[key]) != simple_placeholders(target[key])
    )
    return {
        "source_keys": len(source),
        "target_keys": len(target),
        "missing_keys": missing,
        "extra_keys": extra,
        "blank_translations": blanks,
        "identical_strings_review": same_text,
        "simple_placeholder_check_enabled": check_placeholders,
        "simple_placeholder_mismatches": mismatches,
        "manual_review": [
            "Plural, ICU and other complex message syntax",
            "Intentionally unchanged strings and fallback behavior",
            "Linguistic quality, visual layout and every non-catalog surface",
        ],
        "passed": not (missing or extra or blanks or mismatches),
    }


def self_test():
    source = {"message": {"hello": "Hello {name}", "bye": "Goodbye"}, "brand": "Example"}
    valid = {"message": {"hello": "Bonjour {name}", "bye": "Au revoir"}, "brand": "Example"}
    invalid = {"message": {"hello": "Bonjour", "extra": "X"}, "brand": ""}
    assert audit(string_leaves(source), string_leaves(valid), True)["passed"]
    result = audit(string_leaves(source), string_leaves(invalid), True)
    assert not result["passed"]
    assert result["missing_keys"] == [("message", "bye")]
    assert result["extra_keys"] == [("message", "extra")]
    assert result["blank_translations"] == [("brand",)]
    assert result["simple_placeholder_mismatches"] == [("message", "hello")]
    assert simple_placeholders("{{escaped}}") == []
    try:
        unique_object([("x", "1"), ("x", "2")])
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate keys should be rejected")
    print("Self-test passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--target", type=Path)
    parser.add_argument("--strict", action="store_true", help="Fail if the catalog audit does not pass")
    parser.add_argument(
        "--simple-placeholders", action="store_true",
        help="Compare simple {name} tokens; do not use as a general ICU/printf validator",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.source or not args.target:
        parser.error("--source and --target are required unless running --self-test")
    try:
        report = audit(load_catalog(args.source), load_catalog(args.target), args.simple_placeholders)
    except (OSError, ValueError) as error:
        print(f"Audit input error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return int(args.strict and not report["passed"])


if __name__ == "__main__":
    sys.exit(main())
