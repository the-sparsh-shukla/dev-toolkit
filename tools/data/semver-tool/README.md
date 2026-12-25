# Semver Tool

Parse, compare, and bump semantic versions the way the semver spec defines them — `1.0.0-alpha.1` really is less than `1.0.0-alpha.beta`, and build metadata like `+2013` is ignored when comparing. An optional leading `v` is accepted.

```bash
python3 tools/data/semver-tool/semver_tool.py compare 1.2.3 1.10.0
python3 tools/data/semver-tool/semver_tool.py bump 1.2.3 --part minor
python3 tools/data/semver-tool/semver_tool.py check v2.0.0-rc.1
```
