# File Organizer

Tidy a messy folder (Downloads is the usual suspect) by moving files into category subfolders based on their extension: `Images`, `Documents`, `Audio`, `Video`, `Archives`, `Code`, and `Others` for everything else.

## Usage

```bash
# Preview what would happen to a folder called Downloads — moves nothing
python3 organize_files.py ~/Downloads --dry-run

# Actually organize it
python3 organize_files.py ~/Downloads

# Organize the current folder, including files inside subfolders
python3 organize_files.py . --recursive
```

Details:

- Hidden files (names starting with a dot) are left alone.
- If a file with the same name already exists in the destination, the new one gets a `_1`, `_2`, ... suffix instead of overwriting anything.
- `--dry-run` prints every planned move and changes nothing, so always preview first on a folder you care about.

## Requirements

Python 3.9+ (standard library only).
