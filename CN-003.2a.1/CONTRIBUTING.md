# Contributing to CN-003.2a.1

Thank you for your interest in contributing! This project prioritizes **ethics and safety first**, then reproducibility, then developer experience.

## Core Principles

1. **Ethics and legal compliance before features**
2. **Safety and privacy second**
3. **Reproducibility and pedagogy third**
4. **Developer ergonomics fourth**

If a proposed change improves performance but reduces safety or increases legal risk, **reject the change** until mitigations are in place.

## Contribution Workflow

### 1. Review Requirements

Before starting:
- Read this CONTRIBUTING.md
- Review [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Check existing issues and PRs to avoid duplication

### 2. Create an Issue

Use the appropriate template:
- **New Entry:** `.github/ISSUE_TEMPLATE/new_entry.md`
- **Bug Report:** `.github/ISSUE_TEMPLATE/bug_report.md`
- **Ethics Concern:** `.github/ISSUE_TEMPLATE/ethics_concern.md`

### 3. Work on Your Contribution

**One entry per PR.** Each PR should add or modify a single entry.

**Safe defaults required:**
- Scripts must default to `--dry-run`
- Use small grids and short step counts by default
- Require `--allow-production` for resource-intensive runs
- Seed RNGs for reproducible examples

**Ethical checklist:**
- No PII or real participant data
- Include opt-out language in facilitator materials
- Provide nonvisual descriptions for accessibility
- Verify license compatibility

### 4. Submit a Pull Request

Use the PR template (`.github/PULL_REQUEST_TEMPLATE.md`). Include:

```markdown
## Entry Metadata
**Module:** CN-003.2a
**Entry Type:** kit
**Difficulty:** intermediate
**License:** MIT
**Maintainer:** Concordance Education Working Group (org inbox)
**Technical reviewer:** @handle
**Ethics reviewer:** @handle

## Ethical Risk Note
[Required: describe privacy, safety, or legal risks]

## Mitigation Checklist
- [ ] Sample data used (no PII)
- [ ] --dry-run default implemented
- [ ] Facilitator opt-out language included
- [ ] License compatibility verified
- [ ] Accessibility features present
```

### 5. Review Process

**Triage → Technical → Ethics → Merge**

- **Automated checks:** Markdown lint, link validation, smoke tests
- **Technical review:** Code quality, numerical stability, documentation
- **Ethics review:** Privacy, safety, accessibility, facilitation quality
- **Two approvals required** for executable kits

## Review Standards

### Technical Review Checklist

- [ ] Code runs with `--dry-run` flag
- [ ] Unit tests cover norm conservation, CAP behavior
- [ ] No hardcoded paths or credentials
- [ ] Documentation is clear and complete
- [ ] License headers present

### Ethics Review Checklist

- [ ] No PII or sensitive data
- [ ] Ethical risk note is substantive (not "none identified")
- [ ] Mitigation steps are concrete and verifiable
- [ ] Facilitator materials include opt-outs
- [ ] Accessibility features implemented (alt text, plain language)
- [ ] Legal compliance verified (licensing, data handling)

## Legal and Privacy Requirements

### Data Policy

- **Default to sample data:** All runnable examples use synthetic data
- **No PII:** Never commit personal identifiers, credentials, or keys
- **Use `.env.example`** for configuration templates
- **External storage:** Require org-managed buckets with documented retention

### Legal Escalation

If your contribution involves:
- Personal data or human subjects
- Potentially regulated content
- Third-party code with unclear licensing

**Tag `legal-review`** and notify the org inbox. No merge until legal signoff is recorded in PR comments.

### Consent Requirements

For demos or recordings:
- Require explicit, documented consent
- Provide opt-out and private viewing options
- Do not include participant contact info in public materials

## Testing Requirements

### Required Tests

- **Smoke tests:** `pytest tests/test_smoke.py --dry-run`
- **Unit tests:** Norm conservation, numerical stability, CAP boundaries
- **Script tests:** Run each script with `--dry-run` flag

### Optional Tests

- **Convergence tests:** Run with smaller `dt` and larger `N` to verify convergence
- **Integration tests:** Full workflow from input to output

### Running Tests Locally

```bash
# Smoke tests
pytest tests/test_smoke.py --dry-run

# Unit tests with coverage
pytest tests/ --cov=src --cov-report=term-missing

# Script smoke tests
for script in examples/*.py; do
    python "$script" --dry-run || exit 1
done
```

## Code Style

- **Python:** Follow PEP 8
- **Markdown:** Use `markdownlint` (config in `.markdownlintrc`)
- **Docstrings:** Use NumPy style
- **Comments:** Explain "why", not "what"

## Maintainer Responsibilities

- Respond to ethics issues within 48 hours
- Merge PRs only after two approvals (for executable kits)
- Keep CI green
- Update documentation when patterns change
- Remove outdated or unsafe materials promptly

## Questions or Concerns?

Use the org inbox for all correspondence. Do not include personal emails in public materials.

---

**Remember:** Ethics and safety first. When in doubt, stop and escalate.
