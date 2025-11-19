# 🎓 CN-003.2a.1 — Quantum Interference Educational Module

**Complete ethics-first educational kit for teaching quantum interference through safe, trauma-informed facilitation.**

---

## 🚀 Quick Links

- **[Project Summary](PROJECT_SUMMARY.md)** — Complete overview of architecture, features, and workflows
- **[README](README.md)** — Installation, quick start, ethical risk note
- **[Contributing Guide](CONTRIBUTING.md)** — How to contribute safely and ethically
- **[Copilot Instructions](.github/copilot-instructions.md)** — AI agent guidance for this codebase

---

## 📂 Directory Guide

### For Users

| Path | Description |
|------|-------------|
| `README.md` | Start here: installation, quick start, license |
| **`JUPYTER_QUICKSTART.md`** | **🎮 Interactive notebook guide (RECOMMENDED!)** |
| **`examples/double_slit_notebook.ipynb`** | **📓 Jupyter notebook with sliders, animations, experiments** |
| `examples/double_slit_safe.py` | Command-line simulation (run with `--dry-run`) |
| `examples/generate_sample_outputs.py` | Generate reference plots for documentation |
| `examples/sample_outputs/` | Reference outputs (run generator script to create) |

### For Facilitators

| Path | Description |
|------|-------------|
| `facilitator/facilitator_script.md` | **⭐ Start here:** Complete workshop guide |
| `videos/scripts/03_facilitator_guide.md` | **📹 Video version** of facilitator guide |
| `facilitator/accessibility_notes.md` | Nonvisual descriptions, plain language |
| `facilitator/support_resources.md` | Crisis contacts, mental health resources |
| `assets/placard_template.md` | Print and post at session start |

### For Contributors

| Path | Description |
|------|-------------|
| `CONTRIBUTING.md` | **⭐ Start here:** Contribution guidelines |
| `.github/PULL_REQUEST_TEMPLATE.md` | PR template with ethics checklist |
| `.github/ISSUE_TEMPLATE/` | Issue templates (new entry, bug, ethics) |
| `CODE_OF_CONDUCT.md` | Trauma-informed conduct standards |
| `tests/test_smoke.py` | Smoke test patterns |
| `scripts/check_license_headers.py` | License validation script |

### For Maintainers

| Path | Description |
|------|-------------|
| `.github/workflows/ci.yml` | CI pipeline (lint, tests, metadata checks) |
| `.github/copilot-instructions.md` | AI agent guidance for this project |
| `scripts/validate_pr_metadata.py` | PR metadata checker |

---

## 🎯 Use Cases

### "I want to run a quantum interference demo"

1. Install: `pip install -r requirements.txt`
2. Run: `python examples/double_slit_safe.py --dry-run`
3. Read facilitator script: `facilitator/facilitator_script.md`
4. Print placard: `assets/placard_template.md`

### "I want to facilitate a workshop"

1. Read **`facilitator/facilitator_script.md`** (complete guide)
2. Review **`facilitator/accessibility_notes.md`** (nonvisual descriptions)
3. Print **`assets/placard_template.md`** (post at session start)
4. Prepare **`facilitator/support_resources.md`** (crisis contacts)
5. Test script: `python examples/double_slit_safe.py --dry-run`

### "I want to contribute a new simulation"

1. Read **`CONTRIBUTING.md`** (required reading)
2. Create issue: Use **`.github/ISSUE_TEMPLATE/new_entry.md`**
3. Implement with safe defaults (`--dry-run` default)
4. Add smoke test: **`tests/test_smoke.py`**
5. Submit PR: Use **`.github/PULL_REQUEST_TEMPLATE.md`**
6. Get two approvals (technical + ethics)

### "I found an ethics or safety issue"

1. Create issue: Use **`.github/ISSUE_TEMPLATE/ethics_concern.md`**
2. Tag `ethics` and `urgent` (if critical)
3. Maintainers respond within 48 hours
4. Legal escalation if needed (see CONTRIBUTING.md)

---

## 📜 License Summary

| Component | License | Usage |
|-----------|---------|-------|
| **Code** (`.py` files) | MIT | Permissive, attribution required |
| **Documentation** (`.md` files) | CC BY-SA 4.0 | Share-alike, attribution required |

See **`LICENSE`** for full text.

---

## 🛡️ Safety & Ethics

### Core Principles (Priority Order)

1. **Ethics and legal compliance first**
2. **Safety and privacy second**
3. **Reproducibility and pedagogy third**
4. **Developer ergonomics fourth**

### Key Features

- **Safe defaults:** All scripts default to `--dry-run`
- **Runtime guards:** Norm checks, fail-fast on instability
- **Two-approval workflow:** Technical + ethics reviewers
- **Trauma-informed facilitation:** Opt-outs, support resources
- **Accessibility:** Alt text, plain language, nonvisual descriptions

---

## 🤝 Community

### Contact

**Maintainer:** Concordance Education Working Group  
**Contact:** Use org inbox (see README.md)  
**Do not include personal emails in public materials**

### Code of Conduct

See **`CODE_OF_CONDUCT.md`** for trauma-informed conduct standards.

### Governance

- Two approvals required for executable kits
- Ethics reviewer must be named in PR metadata
- Legal review required for sensitive content
- Response within 48 hours for ethics issues

---

## 📊 CI Status

Every PR runs:
- ✅ Markdown lint
- ✅ Link validation
- ✅ License header checks
- ✅ Dry-run smoke tests
- ✅ PR metadata validation
- 🤖 Automated checklist bot

---

## 🎓 Learning Path

### Beginner

1. Run safe demo: `python examples/double_slit_safe.py --dry-run`
2. Read README: Installation and quick start
3. Review placard: Understand assumptions and limitations

### Intermediate

1. Read facilitator script: Workshop facilitation guide
2. Review accessibility notes: Nonvisual descriptions
3. Explore code: Understand runtime guards and CAP

### Advanced

1. Read contributing guide: Understand workflow
2. Study CI pipeline: Learn automated checks
3. Contribute: Add new simulation or improve docs

---

## 📚 Related Resources

- [Quantum Mechanics Pedagogy](https://arxiv.org/abs/quant-ph/0510032)
- [Trauma-Informed Teaching](https://www.cast.org/impact/universal-design-for-learning-udl)
- [WCAG 2.1 Accessibility](https://www.w3.org/WAI/WCAG21/quickref/)
- [Numerical Stability](https://en.wikipedia.org/wiki/Numerical_stability)

---

## 🙏 Acknowledgments

Built with:
- Ethics-first design principles
- Trauma-informed pedagogy
- Safe-by-default engineering
- Universal design for learning (UDL)

---

**Thank you for prioritizing ethics, safety, and accessibility in quantum education! 🌟**
