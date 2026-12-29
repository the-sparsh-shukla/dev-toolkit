# Tree Printer

Print a folder as a tree, with folders listed before files and each block sorted by name. Dotfiles are left out unless you ask for them, symlinked folders are shown but not followed (so a link loop can't hang it), and depth can be capped.

```bash
python3 tools/files/tree-printer/tree_printer.py .
python3 tools/files/tree-printer/tree_printer.py src --max-depth 2 --hidden
```
