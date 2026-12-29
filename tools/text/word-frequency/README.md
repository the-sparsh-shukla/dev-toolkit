# Word Frequency

Count how often each word shows up in a text file, most frequent first. Matching ignores case and punctuation, and ties come out alphabetically so two runs over the same file always print the same order.

```bash
python3 tools/text/word-frequency/word_frequency.py notes.txt --top 20
python3 tools/text/word-frequency/word_frequency.py essay.txt --min-length 4 --json
```
