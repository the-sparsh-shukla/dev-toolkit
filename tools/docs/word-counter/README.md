# Word Counter

Count words, sentences, paragraphs, lines, and characters in a text or Markdown file, plus an estimated reading time at 200 words per minute. Reads from a file or stdin, and `--json` prints machine-readable counts for scripts.

```bash
python3 tools/docs/word-counter/word_counter.py essay.md
python3 tools/docs/word-counter/word_counter.py essay.md --json
cat notes.txt | python3 tools/docs/word-counter/word_counter.py
```

Counts are deliberately simple: a "word" is any run of non-whitespace, a sentence ends at `.`, `!`, or `?`, and paragraphs are blocks separated by blank lines.
