# Markdown Link Checker

Check a Markdown file for links to local files that no longer exist — moved READMEs, renamed folders, and deleted images are easy to miss by eye. External links (`http://`, `https://`, `mailto:`) and in-page anchors (`#section`) are ignored; everything else is resolved relative to the Markdown file, with URL-encoding undone (`my%20file.md` works) and `#anchor` suffixes stripped before the check.

```bash
python3 tools/docs/markdown-link-checker/markdown_link_checker.py README.md
```

Exits `0` when every local link resolves and `1` (listing the broken targets) otherwise, so it slots into a pre-commit check or CI step. Pairs well with the [Markdown TOC](../markdown-toc/README.md) tool.
