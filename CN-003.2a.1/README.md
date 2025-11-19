# Concordance Quantum Interference Module (CN-003.2a.1)

**Type:** Educational Kit  
**Difficulty:** Intermediate  
**License:** MIT  
**Maintainer:** Concordance Education Working Group

## Purpose

This module provides safe, reproducible quantum interference simulations for educational settings. All scripts default to dry-run mode with sample data, and include ethical guardrails for facilitation.

## Why It Matters

Quantum interference is pedagogically powerful but computationally sensitive. This kit balances scientific rigor with safety by:
- Implementing runtime guards (norm checks, CAP boundaries, fail-fast)
- Defaulting to small grids and short runs
- Requiring explicit `--allow-production` flag for resource-intensive simulations
- Providing trauma-informed facilitation guidelines

## What's Included

```
CN-003.2a.1/
├── examples/
│   ├── double_slit_safe.py          # Safe double-slit simulation
│   ├── double_slit_notebook.ipynb   # Interactive Jupyter notebook
│   └── sample_outputs/              # Reproducible reference outputs
├── facilitator/
│   ├── facilitator_script.md        # Session guide with opt-outs
│   ├── accessibility_notes.md       # Nonvisual descriptions
│   └── support_resources.md         # Local crisis contacts
├── assets/
│   ├── placard_template.pdf         # Printable session placard
│   └── handout_one_page.pdf         # Plain language summary
├── tests/
│   ├── test_smoke.py                # Dry-run smoke tests
│   ├── test_unit.py                 # Norm conservation, CAP tests
│   └── test_convergence.py          # Optional convergence validation
├── scripts/
│   ├── check_license_headers.py
│   └── validate_pr_metadata.py
├── .github/                          # CI workflows and templates
├── README.md                         # This file
├── CONTRIBUTING.md                   # Contribution guide
├── LICENSE                           # MIT License
└── requirements.txt                  # Python dependencies
```

## Quick Start

### Video Tutorials

**New!** Watch our video series for step-by-step guidance:
- 📹 [Quick Start Guide](videos/README.md) (5 min) — Installation and first run
- 📹 [Double-Slit Demo](videos/README.md) (10 min) — Full simulation walkthrough
- 📹 [Facilitator Guide](videos/README.md) (15 min) — Workshop facilitation

All videos include captions, transcripts, and audio descriptions. See `videos/` directory for details.

### Installation

```bash
pip install -r requirements.txt
```

### 🎮 Interactive Jupyter Notebook (Recommended!)

**Best for:** Visual learners, workshops, parameter exploration

```bash
jupyter notebook examples/double_slit_notebook.ipynb
```

**Features:**
- 🎛️ Interactive sliders (adjust slit separation, width, momentum in real-time)
- 🎬 Live animations (watch wavefunction evolve through double slits)
- 📚 Educational content (physics background, numerical methods explanations)
- 🧪 Guided experiments (compare double-slit vs single-slit, explore interference)

**See full guide:** [`JUPYTER_QUICKSTART.md`](JUPYTER_QUICKSTART.md)

---

### 🐍 Command-Line Script (Production Use)

**Best for:** Automated runs, parameter sweeps, HPC clusters

```bash
# Dry-run (default): small grid, short steps, no plots saved
python examples/double_slit_safe.py --dry-run

# Production mode: requires explicit flag
python examples/double_slit_safe.py --allow-production --N 8192 --dt 0.0005 --steps 20000
```

Start with small parameters. Increase only after validating convergence.

## Ethical Risk Note

**Potential risks:**
- **Misinterpretation:** Simulations may be misread as metaphysical "proof" rather than pedagogical models
- **Resource abuse:** Large grids consume significant compute time and energy
- **Accessibility:** Visual-only outputs exclude participants with low vision

**Mitigation:**
- Placard template states assumptions and limitations explicitly
- `--dry-run` default prevents accidental resource waste
- Facilitator script includes nonvisual descriptions and opt-out language
- Plain language handout provides context and references

## Mitigation Checklist

- [x] Sample data used (synthetic wavepackets, no real-world PII)
- [x] `--dry-run` default implemented in all scripts
- [x] Facilitator opt-out language included
- [x] License compatibility verified (MIT for code, CC BY-SA 4.0 for docs)
- [x] Accessibility features: alt text, nonvisual descriptions, plain language summary
- [x] Local support resources template provided

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for:
- PR metadata requirements
- Two-approval rule for executable kits
- Ethics review process
- CI checks (markdown lint, link validation, dry-run smoke tests)

**Contact:** Use the org inbox for all correspondence. Do not include personal emails in public materials.

## License

Code: MIT License (see [LICENSE](LICENSE))  
Documentation: CC BY-SA 4.0

## Acknowledgments

Built with trauma-informed pedagogy principles and safe-by-default engineering practices.
