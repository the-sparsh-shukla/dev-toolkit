# Markdown TOC

Generate a table of contents from any Markdown file's headings, with GitHub-style anchor links (duplicate headings get `-1`, `-2` suffixes, just like GitHub). Headings inside fenced code blocks are ignored.

## Usage

```bash
# Print the TOC for a file
python3 markdown_toc.py README.md

# Only include headings up to level 3
python3 markdown_toc.py README.md --max-depth 3

# Update a TOC in place, between the TOC comment markers in the file
python3 markdown_toc.py README.md --insert
```

For `--insert`, place the standard HTML comment markers named `TOC` (start) and `/TOC` (end) where the table of contents should go, then run the command — everything between the markers is replaced with the generated list. If the markers are missing, the tool reports an error and leaves the file unchanged.

Example output:

```markdown
- [Getting Started](#getting-started)
- [Usage](#usage)
  - [Options](#options)
```

## Requirements

Python 3.9+ (standard library only).
