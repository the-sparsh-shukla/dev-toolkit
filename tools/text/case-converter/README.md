# Case Converter

Convert names between the styles you meet every day: `snake_case`, `kebab-case`, `camelCase`, `PascalCase`, `UPPER_SNAKE`, Title Case, lower, and UPPER. Input can be in any of those styles (or plain spaced words) — it is split into words first, handling boundaries like `HTTPServer` -> `HTTP` + `Server`, then rebuilt in the target style. Acronyms are normalised to lowercase inside words, so `HTTPServer` becomes `http_server` / `HttpServer`.

```bash
python3 tools/text/case-converter/case_converter.py "myVariableName" --style snake
python3 tools/text/case-converter/case_converter.py hello-world --style pascal
python3 tools/text/case-converter/case_converter.py names.txt --style kebab --file
```

With `--file`, each non-empty line of the file is converted in turn — handy for renaming a whole list of variables, routes, or headings.
