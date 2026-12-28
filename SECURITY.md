# Security Policy

## Reporting a vulnerability

Please report security issues privately through GitHub's private vulnerability
reporting for this repository (Security tab -> Report a vulnerability), instead
of opening a public issue. Include the affected endpoint or component, steps to
reproduce with your own test account, and the impact you observed.

Do **not** include real API keys, JWTs, admin credentials, passwords, or other
users' data in any report. If a key may have been exposed, rotate/revoke it
first, then report.

## Scope

- Test only deployments you own or are explicitly authorized to test.
- Do not probe, brute-force, or load-test the public production deployment or
  anyone else's deployment.
- Rate limits, authentication, and API-key checks are security controls; do
  not try to bypass them outside your own local/self-hosted instance.

## Handling keys and tokens

- API keys are shown once at creation. Store them in environment variables or
  a secrets manager, never in code, commits, screenshots, or chat.
- Use the least-privilege scope for each key (for example, chat-scoped keys for
  client apps) and revoke keys that are no longer needed.
- The admin key must never be shared with clients or embedded in frontend code.

## Supported versions

Only the latest code on the default branch and the current production
deployment receive security fixes.
