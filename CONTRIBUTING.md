# Contributing

Contributions should improve precision, reproducibility, accessibility, or practical industry use.

## Technical changes

- Cite primary standards or official guidance for cryptographic claims.
- Label final, informational, draft, and implementation-specific material accurately.
- Do not recommend bespoke cryptographic constructions or unreviewed hybrid combiners.
- Separate key establishment, authentication, and signatures.
- Do not present support, configuration, or a vendor claim as live evidence.
- Record the source date and check existing text when standards change.
- Keep examples fictional and clearly labelled.

## Tooling changes

Use the Python standard library unless a new dependency is explicitly discussed and justified. Run:

```bash
python3 -m unittest discover -s tests -v
python3 tools/readiness_check.py examples/readiness-assessment.json
```

Add or update tests for behavior changes. Test the actual CLI path, not only internal functions. Do not contact third-party systems as part of routine tests; network observations must use an owned or explicitly authorized endpoint.

## Visual changes

Preserve readable labels, provide short and long alternative text in `assets/alt-text.md`, and inspect the final file at its delivered resolution. A visual must not introduce a technical claim that the written guide does not support. For series SVGs, change `tools/generate_series_infographics.py` rather than hand-editing generated files, then regenerate and run the series tests.

## Safety and confidential data

Never submit private keys, secret shared values, passwords, tokens, session keys, decrypted traffic, or a sensitive organization-specific inventory. Remove such material before opening an issue or pull request. See [SECURITY.md](SECURITY.md) for suspected sensitive disclosures.
