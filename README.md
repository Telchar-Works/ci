# Telchar Works CI

Public, generic CI. Merge changes and push release tags on GitLab; GitHub receives them through the mirror. Keep project settings and secrets in callers.

`bun-test` runs `bun install --frozen-lockfile` and `bun test` with a pinned Bun image. Set `working_directory` to the Bun project's directory when needed.

GitLab caller:

```yaml
include:
  - component: $CI_SERVER_FQDN/telchar-works/ci/bun-test@<full-commit-id>
    inputs:
      working_directory: frontend
```

GitHub caller job:

```yaml
jobs:
  bun-test:
    uses: Telchar-Works/ci/.github/workflows/bun-test.yml@<full-commit-id>
    permissions:
      contents: read
    with:
      working_directory: frontend
```

Caller owns triggers, fork approval, permissions, and required checks. On GitHub, require approval for all external contributors. On GitLab, keep fork runs on fork resources. Use `needs review` only for maintainer-requested, commit-bound review automation.

GitLab merge request pipelines run the Bun fixture, yamllint, and GitLab policy tests. Fork contributions need review at the exact commit before a maintainer brings them to a branch in this project for validation. The GitHub mirror runs actionlint, zizmor, and the reusable workflow's Bun fixture.

Verify both forges on the same commit before updating consumer pins. Use the full SHA-256 commit ID, not the release tag. Apply security updates immediately; wait seven days for routine releases.
