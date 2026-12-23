# Changelog

Releases prior to 0.3.0 are documented at https://github.com/nornir-automation/nornir-utils/releases

## v0.4.0

> **nornir-utils 0.4.0 is the last release to support Python 3.10.** Upgrade to Python 3.11 or later before installing the next release.

### Python support
* Add support for Python 3.15. CI now tests Python 3.10 through 3.15.

### Features
* On Nornir 3.7 or later, use `atcp_ping` with `nr.arun` or `task.arun` to check multiple TCP ports on a host concurrently. It accepts the same arguments and returns the same per-port results as `tcp_ping`, which is unchanged. [#91](https://github.com/nornir-automation/nornir-utils/pull/91)

### Typing
With Nornir 3.7 or later, type checkers can infer task result types. For example, `nr.run(task=tcp_ping, ports=[22])` returns `AggregatedResult[dict[int, bool]]`. Existing tasks still work with earlier Nornir versions. [#90](https://github.com/nornir-automation/nornir-utils/pull/90)

| Task | Return type |
| --- | --- |
| `tcp_ping`, `atcp_ping` | `Result[dict[int, bool]]` |
| `echo_data` | `Result[dict[str, Any]]` |
| `write_file` | `Result[None]` |
| `load_json`, `load_yaml` | `Result[Any]` |

### Tooling & CI
* Publish to PyPI with Trusted Publishing when a GitHub Release is published. Pushing a tag alone no longer uploads packages.
* Check task result types with Nornir 3.7.0 and mypy 2.x, fix type errors in the YAML inventory, and run linters on Python 3.14.
* Add unit tests for `echo_data`, `tcp_ping`, and `atcp_ping`. Enforce import ordering and docstring conventions with Ruff.

[Full changelog](https://github.com/nornir-automation/nornir-utils/compare/v0.3.0...v0.4.0)

## v0.3.0

> **Breaking:** the minimum supported Python version is now 3.10 (was 3.6).

### Python support
* Drop Python 3.6/3.7, require Python >= 3.10, and test on 3.10 – 3.14 by @ubaumann in https://github.com/nornir-automation/nornir-utils/pull/35, by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/42 and https://github.com/nornir-automation/nornir-utils/pull/67

### Fixes
* fix(#39): correct result typing by @ohai89 in https://github.com/nornir-automation/nornir-utils/pull/40
* Repair broken link by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/43

### Tooling & CI
* Migrate project from poetry to uv by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/68
* Update GitHub Actions, replace pylama & black with ruff by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/61
* Move remaining content from setup.cfg to pyproject.toml by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/65
* Update code analysis config file by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/66
* Upgrade GitHub Actions with deprecation warnings by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/55
* Fix broken CI by @ogenstad in https://github.com/nornir-automation/nornir-utils/pull/41

### New Contributors
* @ogenstad made their first contribution in https://github.com/nornir-automation/nornir-utils/pull/41
* @ohai89 made their first contribution in https://github.com/nornir-automation/nornir-utils/pull/40

**Full Changelog**: https://github.com/nornir-automation/nornir-utils/compare/v0.2.0...v0.3.0
