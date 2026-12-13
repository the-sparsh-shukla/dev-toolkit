# Password Generator

Generate strong random passwords in the terminal using Python's cryptographically secure `secrets` module. Every password is guaranteed to include at least one character from each enabled group (lowercase, uppercase, digits, symbols).

## Usage

```bash
# One 16-character password
python3 password_generator.py

# Three 20-character passwords
python3 password_generator.py --length 20 --count 3

# No symbols (useful for sites with picky password fields)
python3 password_generator.py --no-symbols --length 24

# Drop digits, and drop easy-to-confuse characters like l, 1, I, O, 0
python3 password_generator.py --no-digits --no-ambiguous
```

## Options

| Flag | Meaning |
| --- | --- |
| `-l`, `--length N` | Password length (default 16, minimum 4) |
| `-n`, `--count N` | How many passwords to print (default 1) |
| `--no-symbols` | Exclude punctuation symbols |
| `--no-digits` | Exclude digits |
| `--no-ambiguous` | Exclude l, 1, I, O, 0 |

## Requirements

Python 3.9+ (standard library only). Store generated passwords in a password manager rather than reusing them.
