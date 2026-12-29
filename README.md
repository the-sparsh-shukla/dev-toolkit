# Dev Toolkit

Personal utility scripts and small open-source tools by Sparsh Shukla.

A growing collection of small, focused utilities I build and use while learning programming. Tools are grouped by purpose into labelled folders, each one uses only the Python standard library, and each can be run right away — nothing to install.

---

## What is inside

| Category | Folder | Tools |
| --- | --- | --- |
| Data | `tools/data/` | JSON Pretty, CSV to JSON, Base64 Tool, JSON Diff, JSON to CSV, Color Converter, Number Base Converter, JWT Decoder, Timestamp Converter, Semver Tool, Subnet Calculator, URL Codec, Cron Explainer, TOML to JSON, Bytes Converter, Duration Tool, Roman Numerals, IPv6 Tool, Unit Converter |
| Security | `tools/security/` | Password Generator, Hash Checker, Password Strength Checker, UUID Generator, Caesar Cipher |
| Files | `tools/files/` | File Organizer, Duplicate Finder, Bulk Rename, Folder Size Reporter, Extension Stats, Text Search, Log Summarizer, Tree Printer, Empty Finder, Checksum Manifest, Archive Lister |
| Documentation | `tools/docs/` | Markdown TOC, Word Counter, Markdown Link Checker, Text Diff, HTML to Text, Markdown Table Formatter, JSON to Markdown Table |
| Text | `tools/text/` | Case Converter, Slugify, Sort Lines, Word Frequency |
| Examples | `tools/examples/` | Hello example |

---

## Data tools

### JSON Pretty — `tools/data/json-pretty/`

Pretty-print, validate, or minify JSON from a file or stdin. Supports sortable keys, configurable indent, and a `--check` mode for scripts.

```bash
python3 tools/data/json-pretty/json_pretty.py data.json --sort-keys
```

Details: [tools/data/json-pretty/README.md](tools/data/json-pretty/README.md)

### CSV to JSON — `tools/data/csv-to-json/`

Convert a CSV file into a JSON array of objects, with optional inference of numbers and booleans. Reads from a file or stdin and can write straight to an output file.

```bash
python3 tools/data/csv-to-json/csv_to_json.py people.csv --indent 2
```

Details: [tools/data/csv-to-json/README.md](tools/data/csv-to-json/README.md)

### Base64 Tool — `tools/data/base64-tool/`

Encode or decode Base64 text, with a URL-safe alphabet option, from an argument, file, or stdin.

```bash
python3 tools/data/base64-tool/base64_tool.py encode "hello world"
```

Details: [tools/data/base64-tool/README.md](tools/data/base64-tool/README.md)

### JSON Diff — `tools/data/json-diff/`

Compare two JSON files key by key and print added, removed, and changed values with their paths.

```bash
python3 tools/data/json-diff/json_diff.py before.json after.json
```

Details: [tools/data/json-diff/README.md](tools/data/json-diff/README.md)

### JSON to CSV — `tools/data/json-to-csv/`

Convert a JSON array of objects (or a single object) into CSV. Columns are the union of all object keys in first-seen order, missing values stay blank, and nested values are written as compact JSON.

```bash
python3 tools/data/json-to-csv/json_to_csv.py people.json
```

Details: [tools/data/json-to-csv/README.md](tools/data/json-to-csv/README.md)

### Color Converter — `tools/data/color-converter/`

Convert colors between hex, RGB, and HSL. Accepts `#ff8000`, `rgb(255, 128, 0)`, plain `255,128,0`, or an `hsl(...)` value and prints the format you ask for.

```bash
python3 tools/data/color-converter/color_converter.py "#ff8000" --to hsl
```

Details: [tools/data/color-converter/README.md](tools/data/color-converter/README.md)

### Number Base Converter — `tools/data/number-base-converter/`

Convert numbers between any bases from 2 to 36, keeping a leading minus sign and ignoring underscores or spaces in the input.

```bash
python3 tools/data/number-base-converter/base_converter.py 255 --to-base 16
```

Details: [tools/data/number-base-converter/README.md](tools/data/number-base-converter/README.md)

### JWT Decoder — `tools/data/jwt-decoder/`

Decode a token's header and payload for inspection, with base64url padding handled for you. The signature is shown but never verified.

```bash
python3 tools/data/jwt-decoder/jwt_decoder.py <token>
```

Details: [tools/data/jwt-decoder/README.md](tools/data/jwt-decoder/README.md)


### Timestamp Converter — `tools/data/timestamp-converter/`

Convert between Unix timestamps and ISO 8601 dates, with a fixed UTC offset option for naive times.

```bash
python3 tools/data/timestamp-converter/timestamp_converter.py 1700000000
```

Details: [tools/data/timestamp-converter/README.md](tools/data/timestamp-converter/README.md)


### Semver Tool — `tools/data/semver-tool/`

Parse, compare, and bump semantic versions per the spec — prerelease ordering included, build metadata ignored.

```bash
python3 tools/data/semver-tool/semver_tool.py compare 1.2.3 1.10.0
```

Details: [tools/data/semver-tool/README.md](tools/data/semver-tool/README.md)


### Subnet Calculator — `tools/data/subnet-calculator/`

Work out network, broadcast, netmask, and usable host range for an IPv4 CIDR address, with JSON output for scripts.

```bash
python3 tools/data/subnet-calculator/subnet_calculator.py 192.168.1.10/24
```

Details: [tools/data/subnet-calculator/README.md](tools/data/subnet-calculator/README.md)


### URL Codec — `tools/data/url-codec/`

Percent-encode/decode URL components with strict error checking, and convert query strings to and from JSON.

```bash
python3 tools/data/url-codec/url_codec.py parse "tag=dev&tag=cli&q=hello+world"
```

Details: [tools/data/url-codec/README.md](tools/data/url-codec/README.md)


### Cron Explainer — `tools/data/cron-explainer/`

Explain a five-field cron expression in plain English and list its next run times, with names, ranges, lists, and steps supported.

```bash
python3 tools/data/cron-explainer/cron_explainer.py "0 9 * * MON-FRI"
```

Details: [tools/data/cron-explainer/README.md](tools/data/cron-explainer/README.md)

### TOML to JSON — `tools/data/toml-to-json/`

Convert a TOML config file into JSON, from a file or stdin. TOML dates and times are written out as ISO 8601 strings.

```bash
python3 tools/data/toml-to-json/toml_to_json.py pyproject.toml --sort-keys
```

Details: [tools/data/toml-to-json/README.md](tools/data/toml-to-json/README.md)


### Bytes Converter — `tools/data/bytes-converter/`

Format a byte count readably (`1536` → `1.5 KiB`), or parse a size like `1.5KiB` / `2MB` back into bytes. Binary units are powers of 1024, decimal units powers of 1000, and `--decimal` switches the formatting.

```bash
python3 tools/data/bytes-converter/bytes_converter.py 1048576
python3 tools/data/bytes-converter/bytes_converter.py "1.5 KiB" --parse
```

Details: [tools/data/bytes-converter/README.md](tools/data/bytes-converter/README.md)


### Duration Tool — `tools/data/duration-tool/`

Parse durations like `1h30m15s`, `01:30:00` or a bare second count into seconds, and format seconds back as compact pieces (`1d 1h 1m 1s`). Bad pieces and out-of-range colon parts are rejected instead of guessed.

```bash
python3 tools/data/duration-tool/duration_tool.py "1h30m"
python3 tools/data/duration-tool/duration_tool.py 90061 --format
```

Details: [tools/data/duration-tool/README.md](tools/data/duration-tool/README.md)


### Roman Numerals — `tools/data/roman-numerals/`

Convert between integers (1–3999) and Roman numerals both ways. Parsing only accepts canonical spellings, so `IIII` or `IC` are errors rather than guesses.

```bash
python3 tools/data/roman-numerals/roman_numerals.py 2026
python3 tools/data/roman-numerals/roman_numerals.py MMXXVI
```

Details: [tools/data/roman-numerals/README.md](tools/data/roman-numerals/README.md)


### IPv6 Tool — `tools/data/ipv6-tool/`

Expand an IPv6 address to all eight groups, compress it back to the canonical `::` form, or summarise it (loopback, link-local, private, multicast, reserved, global). Invalid input is rejected, not repaired.

```bash
python3 tools/data/ipv6-tool/ipv6_tool.py ::1 --mode expand
python3 tools/data/ipv6-tool/ipv6_tool.py 2001:db8::1
```

Details: [tools/data/ipv6-tool/README.md](tools/data/ipv6-tool/README.md)


### Unit Converter — `tools/data/unit-converter/`

Convert length, mass, volume and temperature with exact factors. Temperature handles the offset between scales (100 °C = 212 °F), and mixing categories like km → kg is an error.

```bash
python3 tools/data/unit-converter/unit_converter.py 26.2 mi km
python3 tools/data/unit-converter/unit_converter.py 100 c f
```

Details: [tools/data/unit-converter/README.md](tools/data/unit-converter/README.md)


---

## Security tools

### Password Generator — `tools/security/password-generator/`

Generate strong random passwords using Python's cryptographically secure random module. Adjustable length and count, with options to drop symbols, digits, or ambiguous characters. Every password includes at least one character from each enabled group.

```bash
python3 tools/security/password-generator/password_generator.py --length 20 --count 3
```

Details: [tools/security/password-generator/README.md](tools/security/password-generator/README.md)

### Hash Checker — `tools/security/hash-checker/`

Compute file hashes with MD5, SHA-256, SHA-512, BLAKE2, and more, or verify a file against an expected hash with a script-friendly exit code.

```bash
python3 tools/security/hash-checker/hash_checker.py file.iso --check <expected-hash>
```

Details: [tools/security/hash-checker/README.md](tools/security/hash-checker/README.md)

### Password Strength Checker — `tools/security/password-strength/`

Estimate a password's entropy and strength locally, see which character classes it uses, and get warned if it is a well-known common password.

```bash
python3 tools/security/password-strength/password_strength.py --stdin
```

Details: [tools/security/password-strength/README.md](tools/security/password-strength/README.md)

### UUID Generator — `tools/security/uuid-generator/`

Generate random version 4 or time-based version 1 UUIDs, singly or in a batch, straight from the standard library.

```bash
python3 tools/security/uuid-generator/uuid_generator.py --count 3
```

Details: [tools/security/uuid-generator/README.md](tools/security/uuid-generator/README.md)

### Caesar Cipher — `tools/security/caesar-cipher/`

Shift letters by a fixed amount keeping case and punctuation (`attack` +5 → `fyyfhp`), decode by shifting back, or `--brute` to print all 25 decodings. A learning toy, not real encryption.

```bash
python3 tools/security/caesar-cipher/caesar_cipher.py "attack at dawn" --shift 5
```

Details: [tools/security/caesar-cipher/README.md](tools/security/caesar-cipher/README.md)


---

## File tools

### File Organizer — `tools/files/file-organizer/`

Sort a messy folder into Images, Documents, Audio, Video, Archives, Code, and Others. Close names never overwrite existing files, and `--dry-run` previews every move before anything happens.

```bash
python3 tools/files/file-organizer/organize_files.py ~/Downloads --dry-run
```

Details: [tools/files/file-organizer/README.md](tools/files/file-organizer/README.md)

### Duplicate Finder — `tools/files/duplicate-finder/`

Find files with identical content anywhere in a folder tree, grouped by hash, with the wasted space from extra copies. It reports only — it never deletes anything.

```bash
python3 tools/files/duplicate-finder/duplicate_finder.py ~/Pictures
```

Details: [tools/files/duplicate-finder/README.md](tools/files/duplicate-finder/README.md)

### Bulk Rename — `tools/files/bulk-rename/`

Rename many files at once with text replacement, prefixes/suffixes, and sequence numbers. Dry-run by default, and it never overwrites an existing file.

```bash
python3 tools/files/bulk-rename/bulk_rename.py ~/photos --prefix "2026-" --index --ext .jpg
```

Details: [tools/files/bulk-rename/README.md](tools/files/bulk-rename/README.md)

### Folder Size Reporter — `tools/files/folder-size-reporter/`

Measure any folder tree with total size, file and folder counts, and a largest-files list, in plain text or JSON.

```bash
python3 tools/files/folder-size-reporter/folder_size.py ~/Downloads
```

Details: [tools/files/folder-size-reporter/README.md](tools/files/folder-size-reporter/README.md)

### Extension Stats — `tools/files/extension-stats/`

Summarize a folder by file extension with file counts and total bytes per type, sortable by count or size.

```bash
python3 tools/files/extension-stats/extension_stats.py ~/Downloads --sort size
```

Details: [tools/files/extension-stats/README.md](tools/files/extension-stats/README.md)

### Text Search — `tools/files/text-search/`

Search a whole folder tree for lines containing text, with case-insensitive matching and an optional extension filter.

```bash
python3 tools/files/text-search/text_search.py "TODO" . --ext md,py
```

Details: [tools/files/text-search/README.md](tools/files/text-search/README.md)


### Log Summarizer — `tools/files/log-summarizer/`

Summarize an Apache/Nginx access log: status classes, methods, bytes sent, and the busiest paths and IPs.

```bash
python3 tools/files/log-summarizer/log_summarizer.py access.log --top 10
```

Details: [tools/files/log-summarizer/README.md](tools/files/log-summarizer/README.md)

### Tree Printer — `tools/files/tree-printer/`

Print a directory as a tree, folders first and each block sorted. Dotfiles are skipped by default, symlinked folders are listed but not followed, and `--max-depth` caps the walk.

```bash
python3 tools/files/tree-printer/tree_printer.py . --max-depth 3
```

Details: [tools/files/tree-printer/README.md](tools/files/tree-printer/README.md)


### Empty Finder — `tools/files/empty-finder/`

Find zero-byte files and completely empty folders under a directory, relative to the scan root. A folder holding only a dotfile is not treated as empty, and `--files-only` / `--dirs-only` narrow the report.

```bash
python3 tools/files/empty-finder/empty_finder.py downloads/
```

Details: [tools/files/empty-finder/README.md](tools/files/empty-finder/README.md)


### Checksum Manifest — `tools/files/checksum-manifest/`

Create a SHA-256 manifest for a folder (`<hash>  <relative path>` lines) and verify the folder against it later, with ok / changed / missing reported per file and a non-zero exit when anything differs.

```bash
python3 tools/files/checksum-manifest/checksum_manifest.py create downloads/ -o downloads.sha256
python3 tools/files/checksum-manifest/checksum_manifest.py verify downloads/ downloads.sha256
```

Details: [tools/files/checksum-manifest/README.md](tools/files/checksum-manifest/README.md)


### Archive Lister — `tools/files/archive-lister/`

List a `.zip` or `.tar*` archive's entries and uncompressed sizes without extracting it. Folders end with `/`, and a total line reports the entry count and combined size.

```bash
python3 tools/files/archive-lister/archive_lister.py release.zip
```

Details: [tools/files/archive-lister/README.md](tools/files/archive-lister/README.md)


---

## Documentation tools

### Markdown TOC — `tools/docs/markdown-toc/`

Build a table of contents from Markdown headings with GitHub-style anchor links. Can also update a TOC in place between its markers, and correctly ignores headings inside code blocks.

```bash
python3 tools/docs/markdown-toc/markdown_toc.py README.md
```

Details: [tools/docs/markdown-toc/README.md](tools/docs/markdown-toc/README.md)

### Word Counter — `tools/docs/word-counter/`

Count words, sentences, paragraphs, and estimated reading time in a text or Markdown file, with a JSON output mode for scripts.

```bash
python3 tools/docs/word-counter/word_counter.py essay.md --json
```

Details: [tools/docs/word-counter/README.md](tools/docs/word-counter/README.md)

### Markdown Link Checker — `tools/docs/markdown-link-checker/`

Find links to local files that no longer exist in a Markdown file, ignoring external URLs and in-page anchors, with a script-friendly exit code.

```bash
python3 tools/docs/markdown-link-checker/markdown_link_checker.py README.md
```

Details: [tools/docs/markdown-link-checker/README.md](tools/docs/markdown-link-checker/README.md)

### Text Diff — `tools/docs/text-diff/`

Show a unified diff between two text files, with an added/removed/unchanged summary and a script-friendly exit code.

```bash
python3 tools/docs/text-diff/text_diff.py draft_v1.txt draft_v2.txt
```

Details: [tools/docs/text-diff/README.md](tools/docs/text-diff/README.md)

### HTML to Text — `tools/docs/html-to-text/`

Convert saved HTML to clean plain text with tags stripped, scripts and styles dropped, and entities decoded.

```bash
python3 tools/docs/html-to-text/html_to_text.py page.html
```

Details: [tools/docs/html-to-text/README.md](tools/docs/html-to-text/README.md)


### Markdown Table Formatter — `tools/docs/markdown-table-formatter/`

Turn CSV or TSV into an aligned Markdown table with escaped pipes and padded rows, ready to paste into a README.

```bash
python3 tools/docs/markdown-table-formatter/markdown_table_formatter.py people.csv
```

Details: [tools/docs/markdown-table-formatter/README.md](tools/docs/markdown-table-formatter/README.md)

### JSON to Markdown Table — `tools/docs/json-to-markdown-table/`

Turn a JSON array of objects into a Markdown table. Columns are the union of keys in first-seen order (or your `--columns` list), missing/null values stay blank, nested values print as compact JSON, and pipes/newlines in text are escaped.

```bash
python3 tools/docs/json-to-markdown-table/json_to_markdown_table.py people.json
```

Details: [tools/docs/json-to-markdown-table/README.md](tools/docs/json-to-markdown-table/README.md)


---

## Text tools

### Case Converter — `tools/text/case-converter/`

Convert names between snake_case, kebab-case, camelCase, PascalCase, and more, parsing any of those styles as input.

```bash
python3 tools/text/case-converter/case_converter.py "myVariableName" --style snake
```

Details: [tools/text/case-converter/README.md](tools/text/case-converter/README.md)

### Slugify — `tools/text/slugify/`

Turn titles into URL-friendly slugs with accents folded, punctuation collapsed, and an optional separator and length limit.

```bash
python3 tools/text/slugify/slugify.py "My First Blog Post!"
```

Details: [tools/text/slugify/README.md](tools/text/slugify/README.md)


### Sort Lines — `tools/text/sort-lines/`

Sort lines with optional de-duplication and per-line counts; numeric and case-insensitive modes included.

```bash
python3 tools/text/sort-lines/sort_lines.py names.txt --counts
```

Details: [tools/text/sort-lines/README.md](tools/text/sort-lines/README.md)

### Word Frequency — `tools/text/word-frequency/`

Count word frequencies in a file or stdin, most frequent first, with alphabetical tie-breaking. `--min-length` filters out short words and `--json` prints the top list as an object.

```bash
python3 tools/text/word-frequency/word_frequency.py notes.txt --top 20
```

Details: [tools/text/word-frequency/README.md](tools/text/word-frequency/README.md)


---

## Examples

### Hello — `tools/examples/hello.py`

A tiny starter script that prints a greeting from the Dev Toolkit.

```bash
python3 tools/examples/hello.py
```

---

## Getting started

```bash
git clone https://github.com/the-sparsh-shukla/dev-toolkit.git
cd dev-toolkit
```

Then pick a category folder above, open that tool's README, and run it.

## Running the tests

Every tool is covered by one shared test suite (standard library only):

```bash
python3 -m unittest discover -s tests -v
```

## Project structure

```
dev-toolkit/
|-- tools/
|   |-- data/            # data-format utilities
|   |   |-- base64-tool/
|   |   |-- csv-to-json/
|   |   |-- json-diff/
|   |   |-- json-to-csv/
|   |   |-- color-converter/
|   |   |-- number-base-converter/
|   |   |-- jwt-decoder/
|   |   |-- timestamp-converter/
|   |   |-- semver-tool/
|   |   |-- subnet-calculator/
|   |   |-- url-codec/
|   |   `-- cron-explainer/
|   |   `-- json-pretty/
|-- toml-to-json/
|-- bytes-converter/
|-- duration-tool/
|-- roman-numerals/
|-- ipv6-tool/
|-- unit-converter/
|   |-- security/        # password and access helpers
|   |   |-- hash-checker/
|   |   |-- password-generator/
|   |   |-- uuid-generator/
|   |   `-- password-strength/
|-- caesar-cipher/
|   |-- files/           # folder and file helpers
|   |   |-- bulk-rename/
|   |   |-- duplicate-finder/
|   |   |-- folder-size-reporter/
|   |   |-- extension-stats/
|   |   |-- text-search/
|   |   |-- log-summarizer/
|   |   `-- file-organizer/
|-- tree-printer/
|-- empty-finder/
|-- checksum-manifest/
|-- archive-lister/
|   |-- docs/            # documentation helpers
|   |   |-- markdown-link-checker/
|   |   |-- markdown-toc/
|   |   |-- text-diff/
|   |   |-- html-to-text/
|   |   |-- markdown-table-formatter/
|   |   `-- word-counter/
|-- json-to-markdown-table/
|   |-- text/            # text utilities
|   |   |-- slugify/
|   |   |-- sort-lines/
|   |   `-- case-converter/
|-- word-frequency/
|   `-- examples/        # small starter examples
|       `-- hello.py
|-- tests/               # tests for every tool
|-- .editorconfig
|-- .gitignore
|-- LICENSE
`-- README.md
```

## Contributing

Found a bug, or have a useful small utility to add? Fork the repo, create a small branch with a focused change — pick the right category folder (or ask for a new one), add a README for the tool, and include a test if you can. Then open a PR describing what it does.

## Connect

- GitHub: [@the-sparsh-shukla](https://github.com/the-sparsh-shukla)
- LeetCode: [@sparsh-shukla](https://leetcode.com/u/sparsh-shukla/)
- LinkedIn: [Sparsh Shukla](https://linkedin.com/in/sparsh-shukla)

## License

MIT — see [LICENSE](LICENSE).
