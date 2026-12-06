# Validation status

Validated locally on **6 December 2026** for the initial guide, six-part series expansion, and repository presentation update.

## Passed

- `python3 -m unittest discover -s tests -v` — **18 tests passed**.
- Readiness CLI processed the fictional example and emitted valid JSON.
- Strict mode returned the expected failure for the example’s intentionally incomplete migration.
- A fully migrated synthetic variation passed only after both key establishment and signature records had current live, known-answer, negative, and interoperability evidence.
- Expired, missing, mismatched, and vendor-claim-only PQC evidence was not accepted as current operational proof.
- Secret-bearing input fields were rejected by the readiness validator.
- The TLS wrapper’s complete CLI flow passed with a local simulated OpenSSL 3.5 provider; no network connection was made.
- The installed LibreSSL version was rejected before any network connection, confirming the minimum-version guard.
- All local Markdown links and image references resolved.
- `CITATION.cff` parsed as valid YAML.
- All three overview JPGs were opened and visually reviewed at their saved resolution.
- The 1600×640 README cover PNG was visually reviewed at full and reduced display sizes; its editable SVG passed structural, accessibility, label, and self-containment checks.
- GitHub’s Markdown renderer placed the cover first and preserved the title, navigation, tables, and images.
- Six series guides contain process flows, matching infographics, fictional examples, and stage-exit checks.
- All six SVGs have accessible titles/descriptions, exact labels, no scripts/network loads, and committed output matches the generator.
- The longest series layouts were rendered in a browser-quality 1600-pixel preview without clipping; all flow boxes, evidence panels, and footers were visible.

## Not performed

- No live PQC endpoint was contacted. Real interoperability still requires an authorized OpenSSL 3.5+ environment and a known endpoint.
- No organization-specific readiness assessment, vulnerability scan, compliance audit, or cryptographic-module validation was performed.
- No third-party product, hosted service, or vendor claim was independently certified.

The GitHub Actions workflow repeats the unit tests, example report, and strict-mode check on pushes and pull requests. A passing repository workflow validates the tooling and examples, not any user’s PQC deployment.
