# Password Strength Checker

Check how strong a password is, entirely locally — nothing is sent anywhere or stored. It estimates entropy in bits from the password's length and character mix, labels it from `very weak` to `excellent`, flags well-known common passwords, and suggests mixing character classes and using at least 12 characters.

```bash
python3 tools/security/password-strength/password_strength.py "Tr7!kQ9zmX2wLp"
printf '%s\n' "your password" | python3 tools/security/password-strength/password_strength.py --stdin
```

Prefer `--stdin` for real passwords: a password typed as a command argument can end up in shell history. A good habit pair: generate one with the [Password Generator](../password-generator/README.md), then check it here.
