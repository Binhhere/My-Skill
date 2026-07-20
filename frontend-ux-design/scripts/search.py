#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CLI for device-aware frontend UI/UX search and design-system generation."""

import argparse
import io
import json
import sys

from core import AVAILABLE_STACKS, CSV_CONFIG, DEVICE_CHOICES, MAX_RESULTS, search, search_stack
from design_system import generate_design_system

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")


def format_output(result):
    if "error" in result:
        return f"Error: {result['error']}"

    output = []
    if result.get("stack"):
        output.append("## Frontend UX Design Stack Guidance")
        output.append(
            f"**Stack:** {result['stack']} | **Classified device:** {result['stack_device']} | "
            f"**Requested device:** {result['device']} | **Query:** {result['query']}"
        )
    else:
        output.append("## Frontend UX Design Search Results")
        output.append(
            f"**Domain:** {result['domain']} | **Knowledge surface:** {result['surface']} | "
            f"**Requested device:** {result['device']} | **Query:** {result['query']}"
        )
    output.append(f"**Sources:** {', '.join(result.get('files', []))} | **Found:** {result['count']} results")
    if result.get("note"):
        output.append(f"**Note:** {result['note']}")
    output.append("")

    for index, row in enumerate(result["results"], 1):
        output.append(f"### Result {index}")
        for key, value in row.items():
            value_string = str(value)
            if len(value_string) > 300:
                value_string = value_string[:300] + "..."
            output.append(f"- **{key}:** {value_string}")
        output.append("")
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="Device-aware frontend UI/UX search")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--device", choices=DEVICE_CHOICES, default="all", help="Knowledge layer: desktop, handheld, or all")
    parser.add_argument("--domain", "-d", choices=list(CSV_CONFIG.keys()), help="Search domain")
    parser.add_argument("--stack", "-s", choices=AVAILABLE_STACKS, help="Stack-specific guidance")
    parser.add_argument("--max-results", "-n", type=int, default=MAX_RESULTS, help="Maximum results")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--design-system", "-ds", action="store_true", help="Generate a design-system recommendation")
    parser.add_argument("--project-name", "-p", type=str, default=None, help="Project name")
    parser.add_argument("--format", "-f", choices=["ascii", "markdown"], default="ascii", help="Design-system output format")
    parser.add_argument("--persist", action="store_true", help="Save the design system under design-system/")
    parser.add_argument("--page", type=str, default=None, help="Create a page-specific override")
    parser.add_argument("--output-dir", "-o", type=str, default=None, help="Persistence output directory")
    args = parser.parse_args()

    if args.design_system:
        result = generate_design_system(
            args.query,
            args.project_name,
            args.format,
            persist=args.persist,
            page=args.page,
            output_dir=args.output_dir,
            device=args.device,
        )
        print(result)
        return

    if args.stack:
        result = search_stack(args.query, args.stack, args.max_results, device=args.device)
    else:
        result = search(args.query, args.domain, args.max_results, device=args.device)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(format_output(result))


if __name__ == "__main__":
    main()
