
# Security Review Playbook

Use this reference for applications, APIs, scripts, infrastructure and software architecture.

## 1. Threat Model

First establish:

- What is being protected?
- Who can access it?
- Who might attack it?
- What entry points exist?
- What happens if access is abused?
- What is the worst realistic outcome?

Consider external attackers, malicious users, compromised accounts, insiders and compromised dependencies.

Do not assume every project has the same threat model.

## 2. Authentication

Check:

- Are passwords stored safely?
- Are sessions protected?
- Are tokens generated securely?
- Can sessions be stolen or reused?
- Are login attempts limited?
- Is password recovery safe?
- Are expired credentials rejected?
- Is multi-factor authentication appropriate?

## 3. Authorization

Check:

- Can users access other users' data?
- Are permissions checked on the server?
- Are admin routes protected?
- Are object IDs trusted?
- Can roles be changed without permission?
- Are background jobs running with excessive privileges?

Pay special attention to IDOR and broken object-level authorization.

Being logged in does not mean a user should access everything.

## 4. Input and Injection

Look for:

- SQL injection.
- Command injection.
- Cross-site scripting.
- Template injection.
- Path traversal.
- Unsafe deserialization.
- LDAP injection.
- Header injection.

Check whether untrusted input reaches dangerous operations.

Prefer parameterized queries, safe APIs, strict validation and context-aware output encoding.

## 5. Secrets

Look for:

- API keys in source code.
- Credentials in configuration.
- Private keys in repositories.
- Tokens in logs.
- Secrets in frontend bundles.
- Secrets committed in Git history.

Never print full discovered secrets in review output.

If a real credential is exposed, recommend revoking and rotating it. Removing it from the latest commit alone may not be enough.

## 6. Data Protection

Check:

- Is sensitive data collected unnecessarily?
- Is it encrypted in transit?
- Is encryption at rest appropriate?
- Are logs leaking personal information?
- Are backups protected?
- Are data retention rules clear?
- Are exports protected?
- Can deleted data be recovered unexpectedly?

## 7. File and Upload Security

Check:

- Path traversal.
- Unsafe filenames.
- MIME type assumptions.
- File size limits.
- Executable uploads.
- Public storage exposure.
- Temporary file handling.
- Symlink handling.
- Archive extraction.

Do not trust file extensions alone.

## 8. API Security

Check:

- Rate limiting.
- Authentication.
- Authorization.
- Request size limits.
- Input validation.
- Error disclosure.
- CORS configuration.
- Pagination limits.
- Abuse controls.
- Webhook signature verification.

CORS is not an authentication system.

## 9. Dependencies

Check:

- Unknown packages.
- Unpinned versions.
- Abandoned dependencies.
- Suspicious installation scripts.
- Unnecessary permissions.
- Missing lockfiles.
- Known vulnerable versions when reliable advisory data is available.

Do not claim a dependency is vulnerable without evidence from a reliable advisory or scanner.

## 10. Infrastructure

Check:

- Publicly exposed services.
- Excessive cloud permissions.
- Insecure network rules.
- Unprotected admin panels.
- Missing backups.
- Unprotected deployment credentials.
- Unsafe CI/CD secrets.
- Missing environment separation.

## 11. Findings

Every security finding must include:

1. Severity.
2. Confidence.
3. Affected file or component.
4. Attacker requirements.
5. Attack path.
6. Impact.
7. Recommended fix.

Never exaggerate theoretical risks into confirmed vulnerabilities.

Prioritize issues that can actually be exploited.
