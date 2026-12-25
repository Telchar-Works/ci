# Telchar Works CI

Reusable CI for GitHub Actions, GitLab CI, or repositories that use both. Each forge has its own entry point; neither requires the other.

`bun-test` runs `bun install --frozen-lockfile` and `bun test` with a pinned Bun image. Set `working_directory` to the Bun project's directory when needed.

## Choose your setup

| Consumer setup | Where to configure CI |
| --- | --- |
| GitHub-only | Call the GitHub reusable workflow from your repository. |
| GitLab-only | Include the GitLab CI component in your project. |
| GitHub-primary | Call the GitHub workflow and enforce merge checks on GitHub. A passive GitLab mirror needs no CI. |
| GitLab-primary | Include the GitLab component and enforce merge checks on GitLab. A passive GitHub mirror needs no Actions. |

If both forges need active CI, use each entry point for the checks that forge owns. Keep one authoritative merge gate and avoid duplicate runs, releases, and notifications.

## GitLab CI

In the consumer's `.gitlab-ci.yml` on GitLab.com:

```yaml
include:
  - component: gitlab.com/telchar-works/ci/bun-test@<full-commit-id>
    inputs:
      working_directory: frontend
```

GitLab components must be hosted on the same GitLab instance as the caller. On a self-managed instance, mirror the component project there and use its local address and commit ID.

## GitHub Actions

In the consumer's workflow file:

```yaml
jobs:
  bun-test:
    uses: Telchar-Works/ci/.github/workflows/bun-test.yml@<full-commit-id>
    permissions:
      contents: read
    with:
      working_directory: frontend
```

## Caller responsibilities

Pin each reference to the full commit ID available on that forge, rather than a release tag. Apply security updates immediately; wait seven days for routine releases.

The caller owns triggers, fork approval, permissions, secrets, and required checks. On GitHub, require approval for all external contributors. On GitLab, keep fork runs on fork resources. Use `needs review` only for maintainer-requested, commit-bound review automation.

## Maintaining this repository

GitLab is canonical for `telchar-ci`. Merge changes and push release tags there; the GitHub repository receives them through the HTTPS push mirror. Consumers can use either forge independently.

GitLab merge request pipelines run the Bun fixture, yamllint, and GitLab policy tests. Fork contributions need review at the exact commit before a maintainer brings them to a branch in this project for validation. The GitHub mirror runs actionlint, zizmor, and the reusable workflow's Bun fixture.

Verify both forge implementations on the same commit before updating consumer pins.
