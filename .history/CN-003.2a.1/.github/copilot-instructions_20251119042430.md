# Copilot Instructions — CN-003.2a.1 Quantum Interference Module

**Purpose:** Guide AI coding agents to contribute ethically, safely, and effectively to this educational quantum simulation project.

## Core Principles (Priority Order)

1. **Ethics and legal compliance first**
2. **Safety and privacy second**  
3. **Reproducibility and pedagogy third**
4. **Developer ergonomics fourth**

**Rule:** If a proposed change improves performance but reduces safety or increases legal risk, **reject it** until mitigations are in place.

---

## Architecture Overview

**Single-module educational kit** for quantum interference simulations with trauma-informed facilitation materials.

### Key Components

- **`examples/double_slit_safe.py`** — Main simulation with runtime guards, defaults to `--dry-run`
- **`facilitator/`** — Workshop scripts, accessibility notes, support resources
- **`tests/`** — Smoke tests (dry-run validation) and future unit tests
- **`.github/`** — CI workflows, PR/issue templates with ethics checklists

### Safe-by-Default Design

- All scripts default to `--dry-run` (small grids, short steps)
- Require `--allow-production` flag for resource-intensive runs
- Norm conservation checks fail-fast on numerical instability
- Complex absorbing potentials (CAP) prevent edge reflections

---

## Critical Workflows

### Adding a New Simulation

1. **Create issue** using `.github/ISSUE_TEMPLATE/new_entry.md`
2. **Include ethical risk note** (required, must be substantive)
3. **Implement safe defaults:**
   ```python
   parser.add_argument('--dry-run', action='store_true', default=True)
   parser.add_argument('--allow-production', action='store_true', default=False)
   ```
4. **Add runtime guards:**
   - Norm conservation checks every ~10% of steps
   - Fail-fast on drift > tolerance
   - Log initial/final norms
5. **Write smoke test** in `tests/test_smoke.py`
6. **Submit PR** with two reviewers: technical + ethics

### Running Simulations

```bash
# Safe default (always test this first)
python examples/double_slit_safe.py --dry-run

# Production mode (explicit opt-in)
python examples/double_slit_safe.py --allow-production --N 8192 --steps 20000
```

### CI Checks

Every PR triggers:
- Markdown lint (`markdownlint-cli2`)
- Link validation
- License header checks (`scripts/check_license_headers.py`)
- Dry-run smoke tests (`pytest tests/test_smoke.py`)
- PR metadata validation (`scripts/validate_pr_metadata.py`)

---

## Project-Specific Conventions

### Code Style

**Python:**
- Follow PEP 8
- Use NumPy-style docstrings
- Add license header to all source files:
  ```python
  """
  filename.py
  Brief description.
  
  License: MIT (see LICENSE)
  """
  ```

**Markdown:**
- Use blank lines around lists (avoid MD032 lint errors)
- Specify language for fenced code blocks
- Use level-1 headings as first line

### Numerical Stability Patterns

**Always include:**
```python
def check_norm(psi, dx, dy, initial_norm, step, tolerance=1e-6):
    current_norm = np.sum(np.abs(psi)**2) * dx * dy
    drift = abs(current_norm - initial_norm)
    if drift > tolerance:
        print(f"❌ ERROR: Norm drift {drift:.2e} exceeds tolerance")
        sys.exit(1)
    return current_norm
```

**Call in simulation loop:**
```python
if step % max(1, steps // 10) == 0:
    check_norm(psi, dx, dy, initial_norm, step)
```

### CAP Implementation

```python
def complex_absorbing_potential(x, y, L, cap_width, cap_strength):
    cap = np.zeros_like(x, dtype=complex)
    # Quadratic ramp at boundaries
    left_mask = x < cap_width
    cap[left_mask] -= 1j * cap_strength * ((cap_width - x[left_mask]) / cap_width)**2
    # ... repeat for right, top, bottom
    return cap
```

---

## Gotchas & Safety

### Security

- **Never commit credentials** (use `.env.example` templates)
- **No PII in repo** (use synthetic data only)
- **Hardcoded passwords prohibited** (externalize all secrets)

### Privacy

- **Facilitator materials:** Include opt-out language, trauma-informed practices
- **Support resources:** Provide local crisis contacts, no personal info
- **Recordings:** Require explicit consent, offer private alternatives

### Legal

- **License compatibility:** All third-party code must be MIT-compatible
- **Attribution:** Include license headers in all source files
- **Dual licensing:** Code is MIT, docs are CC BY-SA 4.0

### Numerical Pitfalls

- **Timestep too large** → norm drift → fail-fast triggers
- **Grid too coarse** → spurious reflections → enable CAP
- **No CAP** → edge reflections contaminate results
- **Nyquist violation** → aliasing artifacts → reduce dt or increase N

---

## Ethical Review Checklist

Before merging any PR with executable code:

- [ ] **Ethical risk note present** (substantive, not "none identified")
- [ ] **Mitigation steps concrete** (specific, verifiable actions)
- [ ] **Safe defaults implemented** (`--dry-run` default)
- [ ] **Facilitator opt-outs included** (non-shaming language)
- [ ] **Accessibility features present** (alt text, plain language, nonvisual descriptions)
- [ ] **Two approvals obtained** (technical + ethics reviewers)
- [ ] **CI passes** (lint, tests, metadata)

---

## Key Files to Reference

| File | Purpose | When to Edit |
|------|---------|--------------|
| `examples/double_slit_safe.py` | Canonical safe simulation pattern | Adding new simulations |
| `facilitator/facilitator_script.md` | Workshop facilitation guide | Updating pedagogy |
| `facilitator/accessibility_notes.md` | Nonvisual descriptions | Adding visualizations |
| `CONTRIBUTING.md` | Contribution guidelines | Changing workflows |
| `.github/workflows/ci.yml` | CI pipeline | Adding checks |
| `tests/test_smoke.py` | Smoke test patterns | Adding scripts |

---

## Common Tasks

### Adding a Unit Test

```python
# tests/test_unit.py
import numpy as np
from examples.double_slit_safe import gaussian_wavepacket, check_norm

def test_norm_conservation():
    x = np.linspace(0, 10, 256)
    y = np.linspace(0, 10, 256)
    X, Y = np.meshgrid(x, y)
    psi = gaussian_wavepacket(X, Y, 5, 5, 0, 0, 1)
    
    dx = dy = x[1] - x[0]
    norm = np.sum(np.abs(psi)**2) * dx * dy
    assert np.abs(norm - 1.0) < 1e-6, "Initial wavepacket not normalized"
```

### Updating Facilitator Materials

1. Edit `facilitator/facilitator_script.md`
2. Test with screen reader (NVDA, JAWS, VoiceOver)
3. Get feedback from target audience
4. Update accessibility notes if visuals change
5. Submit PR with ethics reviewer

### Responding to Ethics Issues

1. **Acknowledge within 48 hours** (even if no immediate fix)
2. **Prioritize ethics issues** (label `urgent` if safety-critical)
3. **Document mitigation** (record in PR or issue comments)
4. **Update guidelines** (if pattern emerges, update CONTRIBUTING.md)

---

## Questions to Ask

When reviewing PRs or issues, consider:

- **Safety:** Could this cause accidental resource waste or harm?
- **Privacy:** Does this handle participant data appropriately?
- **Accessibility:** Can all learners access this content?
- **Pedagogy:** Does this reinforce misconceptions or mysticism?
- **Legal:** Are licenses clear and compatible?

---

## Maintainer Contact

**Use org inbox** for all correspondence (see README.md).  
**Do not include personal emails** in public materials.

---

## Summary

This is an **ethics-first educational project**. When in doubt:
1. Default to safety
2. Escalate to ethics reviewers
3. Document mitigations explicitly
4. Never merge without two approvals (for executable kits)

**Remember:** Performance < Safety < Ethics
