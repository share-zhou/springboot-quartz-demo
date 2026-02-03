 # Input Deduplication Script Design
 
 ## Overview Design
 
 This document describes a small Python utility that removes duplicate
 items from input text. The input may come from a file, a direct command
 line string, or standard input. Multiple separators are supported,
 including commas, semicolons, whitespace, and newlines. The output keeps
 the original order of first appearance.
 
 ## Detailed Design
 
 ### Command Line Interface
 
 - `-f, --file`: Read input from a file path.
 - `-s, --string`: Read input from a direct string argument.
 - `--encoding`: Optional encoding for file input (default: utf-8).
 - `--output-sep`: Output delimiter (default: newline).
 
 Behavior rules:
 
 1. If both `--file` and `--string` are provided, `--string` is used
    and the file is ignored to avoid ambiguous input sources.
 2. If neither is provided, the script reads from standard input.
 3. Tokens are split by a default separator regex that accepts commas,
    semicolons, and any whitespace.
 4. Empty tokens are discarded.
 5. Deduplication preserves the original order.
 
 ### Core Logic
 
 - Read input text based on the selected source.
 - Split text using a regex pattern: `[,\s;]+`.
 - Iterate tokens, keep a `set` for membership checks.
 - Append unseen tokens to the output list.
 - Join the output list with the chosen output separator.
 
 ### Error Handling
 
 - Invalid file paths raise a clear error with a non-zero exit code.
 - Unexpected exceptions are reported with a concise message.
 
 ## Flow Design
 
 1. Parse CLI arguments.
 2. Determine input source (string -> file -> stdin).
 3. Read raw input text.
 4. Split into tokens by separators.
 5. Deduplicate while preserving order.
 6. Print the result to stdout.
 
 ## Data Flow Design
 
 Input text -> tokenizer -> ordered dedup -> output formatter.
 
 ## Database Design
 
 Not applicable. This utility is file/CLI based and does not require
 persistent storage.
 
