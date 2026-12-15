# JWT Decoder

Decode the header and payload of a JSON Web Token for inspection. The signature segment is shown as-is and is **not** verified, so this is for reading claims in development and debugging only.

```bash
python3 tools/data/jwt-decoder/jwt_decoder.py eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIn0.signature
```
