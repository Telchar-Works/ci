# Telchar Works CI

Public, generic CI. GitLab is canonical; GitHub is the mirror. Keep project settings and secrets in callers.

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

Caller owns triggers, fork approval, permissions, and required checks. On GitHub, open an approval request for every external revision; on GitLab, keep fork runs on fork resources. Use `needs review` only for maintainer-requested, commit-bound review automation.

Test both forges before updating consumer pins. Apply security updates immediately; wait seven days for routine releases.
