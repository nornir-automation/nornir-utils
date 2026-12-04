# Changelog

Releases prior to 0.3.0 are documented at https://github.com/nornir-automation/nornir-utils/releases

## Unreleased

### Features
* Add `atcp_ping`, the asynchronous counterpart of `tcp_ping`, to run with `nr.arun` or `task.arun` on nornir 3.7 or later. It tests the ports of a host concurrently, so a host takes at most `timeout` seconds whatever the number of ports. `tcp_ping` is unchanged.

### Typing
* The tasks now declare the type of their result: `tcp_ping` returns `Result[dict[int, bool]]`, `echo_data` returns `Result[dict[str, Any]]`, `write_file` returns `Result[None]`, and `load_json` and `load_yaml` return `Result[Any]`. With nornir 3.7 or later, type checkers give the result of `nr.run(task=tcp_ping, ...)` the type `AggregatedResult[dict[int, bool]]`. Nothing changes at runtime, and nornir releases before 3.7 are still supported.

### Tooling & CI
* Develop and type-check against nornir 3.7.0b1
* Upgrade mypy from 1.0.1 to 2.x, fix the type errors it reports in the YAML inventory, and run the linters job on Python 3.14 again
* Check the result types of the tasks with mypy (`tests/typing/check_task_results.py`)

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
