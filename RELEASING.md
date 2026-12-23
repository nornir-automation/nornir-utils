# Releasing nornir-utils

Publishing a GitHub Release starts [release.yaml](.github/workflows/release.yaml).
This includes published pre-releases. Saving a draft or pushing a tag alone
does not upload anything to PyPI.

## One-time setup

1. In [GitHub Environments](https://github.com/nornir-automation/nornir-utils/settings/environments),
   create an environment named `pypi` or edit the existing one.
2. Under **Deployment branches and tags**, choose **Selected branches and tags**.
   Add a **Tag** rule for `v*` and leave branches disallowed.
3. For manual approval, enable **Required reviewers** and select a maintainer
   or team. Enable **Prevent self-review** only if a second maintainer can
   approve releases. Save the settings. No environment secrets are needed.
4. Open [Publishing for nornir-utils on PyPI](https://pypi.org/manage/project/nornir-utils/settings/publishing/).
   Select **GitHub** and add a trusted publisher using the values below.

| PyPI field | Value |
| --- | --- |
| Owner | `nornir-automation` |
| Repository name | `nornir-utils` |
| Workflow name | `release.yaml` |
| Environment name | `pypi` |

Use the workflow filename alone. Only the publish job requests an OIDC token.
See the [PyPI setup guide](https://docs.pypi.org/trusted-publishers/adding-a-publisher/)
and [GitHub environment settings](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

## Publish a version

1. Update `version` in `pyproject.toml`, run `uv lock`, and prepare the release
   notes in [CHANGELOG.md](CHANGELOG.md). Merge the changes after CI passes.
2. [Draft a GitHub Release](https://github.com/nornir-automation/nornir-utils/releases/new)
   targeting the merged commit. Use `v` followed by the exact project version,
   for example `v0.4.0`. Copy the release notes from the changelog.
3. Publish the release. The workflow checks the tag against the project version,
   builds the source distribution and wheel, and imports the installed wheel
   in an isolated environment. Run `make wheel` to check the build locally.
4. Follow the [workflow run](https://github.com/nornir-automation/nornir-utils/actions/workflows/release.yaml).
   If approval is enabled, review the tag and commit before approving the
   `pypi` deployment. Verify both files on [PyPI](https://pypi.org/project/nornir-utils/#files).

After the first successful upload, remove the old `PYPI_PASSWORD` repository
secret if present. Revoke the corresponding PyPI token once you have confirmed
that no other workflow uses it.
