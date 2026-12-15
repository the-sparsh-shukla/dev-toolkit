# Bulk Rename

Rename a whole folder of files in one go: replace text in names, add a prefix or suffix, and/or append sequence numbers (`_1`, `_2`, ...). It only touches files in the folder you point it at (not recursive), can limit itself to one extension, and — importantly — is a **dry run by default**: it prints the plan and changes nothing until you add `--apply`. Renames that would overwrite an existing file are skipped, never forced.

```bash
python3 tools/files/bulk-rename/bulk_rename.py ~/photos --prefix "2026-" --index --ext .jpg
python3 tools/files/bulk-rename/bulk_rename.py ~/photos --prefix "2026-" --index --ext .jpg --apply
python3 tools/files/bulk-rename/bulk_rename.py . --find "IMG_" --replace "photo_"
```
