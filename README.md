<div align="center">

<img src="assets/flow.svg" alt="openapi-guard workflow" width="100%">

# OpenAPI Guard

**Catch removed operations and newly required request inputs before clients discover them.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![MIT](https://img.shields.io/badge/license-MIT-8B5CF6)

</div>

An API can remain syntactically valid while silently breaking existing clients. OpenAPI Guard compares two JSON OpenAPI documents and highlights contract changes that commonly require a coordinated client update.

## Features

- Detect removed paths and HTTP operations.
- Flag newly required parameters and request bodies.
- Report removed response status codes.
- Emit readable text or machine-readable JSON without network access.

## Quick start

Python 3.10 or newer. No third-party packages are required.

```bash
python3 main.py old-openapi.json new-openapi.json
python3 main.py old-openapi.json new-openapi.json --json
```

Run python3 main.py --help for the full command reference.

## Verify

```bash
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

Tests use temporary files and synthetic input.

## Data and privacy

All processing happens locally. There are no network calls, telemetry or API keys.

## Project layout

- main.py — application and built-in self-test.
- tests/test_main.py — automated core checks.
- assets/flow.svg — animated workflow mark.
- LICENSE — MIT.

## Contributing

Include a small reproducible input with bug reports. Keep pull requests focused and run the test suite before submitting.

## License

MIT. See [LICENSE](LICENSE).
