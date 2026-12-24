# Development

The capability must remain provider-neutral and must not import Core, cloud SDKs, or telemetry SDKs. Add focused tests for input bounds, hidden representation, explicit disclosure, safe errors, cancellation, and protocol conformance. Do not put sample credentials in fixtures.

```bash
python -m pip install -e '.[dev]'
pytest
ruff check src tests
ruff format --check src tests
mypy
python -m build
```

Python 3.11–3.14 is the declared support range. Package builds and local tests are stabilization evidence only; hosted CI and release provenance remain separate.

## Release readiness

The README identifies this `0.1.0a1` package as an unpublished alpha review candidate. CI validates
the Python 3.11–3.14 matrix, audits dependencies, builds a wheel and source distribution, and
installs each archive into a separate temporary target without resolving dependencies before
verifying imports. There is no package-publishing job, and these checks do not establish release
provenance.

Before a release:

- Update the package version and changelog for the exact release contents. Review the Python range,
  Pydantic dependency bound, optional Core control extra, license metadata, and packaged README.
- Require the hosted matrix, dependency audit, and distribution builds on the exact release commit.
- Install and exercise the wheel and source distribution in a clean environment, both with and
  without the optional Core control extra. Inspect archive contents and metadata, including
  `Requires-Python` and dependencies.
- Review the public secret-handling contract: safe representations and errors, explicit disclosure,
  cancellation propagation, bounded values, and the limits around zeroization, provider IAM, and
  connection rotation. Verify adapters against the released contract with deterministic clients;
  document provider-specific evidence separately.
- Add and review a protected publishing workflow with artifact provenance and short-lived
  credentials, such as trusted publishing with OIDC where the registry supports it. Verify registry
  ownership and release permissions before enabling publication.

Do not publish from a local checkout or imply provider or deployment readiness from contract-package
checks alone.
