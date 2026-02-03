#!/usr/bin/env python3
"""
Deduplicate input tokens split by multiple separators.
"""
from __future__ import annotations

import argparse
import re
import sys
from typing import Iterable, List


DEFAULT_SPLIT_REGEX = r"[,\s;]+"


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Remove duplicate tokens from input. "
            "Input can be a file, a direct string, or stdin."
        )
    )
    parser.add_argument(
        "-f",
        "--file",
        help="Input file path.",
    )
    parser.add_argument(
        "-s",
        "--string",
        help="Input text provided directly in the command line.",
    )
    parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for --file (default: utf-8).",
    )
    parser.add_argument(
        "--output-sep",
        default="\n",
        help="Output separator (default: newline).",
    )
    parser.add_argument(
        "--split-regex",
        default=DEFAULT_SPLIT_REGEX,
        help="Regex used to split tokens (default: comma/semicolon/whitespace).",
    )
    return parser.parse_args(argv)


def read_input_text(args: argparse.Namespace) -> str:
    if args.string is not None:
        return args.string
    if args.file is not None:
        try:
            with open(args.file, "r", encoding=args.encoding) as handle:
                return handle.read()
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"File not found: {args.file}") from exc
    return sys.stdin.read()


def tokenize(text: str, split_regex: str) -> List[str]:
    return [token for token in re.split(split_regex, text) if token]


def deduplicate(tokens: Iterable[str]) -> List[str]:
    # Preserve first-seen order for readability and stability.
    seen = set()
    result: List[str] = []
    for token in tokens:
        if token not in seen:
            seen.add(token)
            result.append(token)
    return result


def main(argv: List[str]) -> int:
    args = parse_args(argv)
    try:
        text = read_input_text(args)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    tokens = tokenize(text, args.split_regex)
    unique_tokens = deduplicate(tokens)
    output = args.output_sep.join(unique_tokens)

    sys.stdout.write(output)
    if not output.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
