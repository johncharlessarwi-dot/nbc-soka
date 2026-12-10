# Security Policy

## Supported versions

Security fixes are applied to the latest code on the `main` branch. Older
commits and unofficial forks are not maintained by this project.

## Reporting a vulnerability

Please do not publish exploitable details in a public issue or pull request.
Use GitHub's **Report a vulnerability** option in the repository's Security
tab to send a private report to the maintainers.

Include, where possible:

- The affected component, file, and version or commit.
- A concise description of the impact and the conditions required.
- Reproduction steps or a minimal proof of concept that does not expose real
  user data.
- Any suggested mitigation.

Please allow maintainers reasonable time to investigate and prepare a fix
before publicly disclosing the issue.

## Runtime security expectations

- Run the API container as the unprivileged `app` user (UID/GID 10001).
- Mount the data directory read-only when serving the API.
- Keep API and scraper credentials out of the repository and Docker build
  context; use deployment-platform secret storage for any future credentials.
- Keep GitHub Actions permissions scoped to the job that needs them.
- Review dependency-audit failures before merging dependency updates.
