# URL Codec

Percent-encode and decode single URL components, and convert query strings to and from JSON. Decoding is strict — a malformed escape like `%zz` or bytes that are not valid UTF-8 are errors instead of being passed through quietly. A `+` is a literal plus when decoding a path segment; add `--plus` to read it as a space, the query-string way.

```bash
python3 tools/data/url-codec/url_codec.py encode "a b/c?d=e"
python3 tools/data/url-codec/url_codec.py decode "a%20b%2Fc"
python3 tools/data/url-codec/url_codec.py parse "tag=dev&tag=cli&q=hello+world"
python3 tools/data/url-codec/url_codec.py build '{"tag": ["dev", "cli"], "q": "hello world"}'
```
