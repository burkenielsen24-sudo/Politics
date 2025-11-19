# 🎉 Interactive Jupyter Notebook Added!

**CN-003.2a.1 now includes a complete interactive notebook for visual learning and parameter exploration.**

---

## What Was Added

### 📓 `examples/double_slit_notebook.ipynb`

**A comprehensive 20-cell Jupyter notebook** featuring:

#### 🎮 Interactive Features
- **Parameter sliders** — Adjust slit separation, width, momentum, wave packet width in real-time
- **Live animations** — Watch wavefunction evolve through double slits frame-by-frame
- **Toggle controls** — Switch between animation and static plots
- **Single-click execution** — Run simulations with "Run Simulation" button

#### 📚 Educational Content
- **Physics background** — Wave-particle duality, quantum interference, Schrödinger equation
- **Numerical methods** — Split-step Fourier method explained step-by-step
- **Guided experiments** — Compare double-slit vs single-slit patterns
- **Reflection questions** — Conceptual understanding checks
- **Further reading** — Foundational papers, textbooks, online resources

#### ✅ Safety & Ethics
- **Opt-out statement** — Clear guidance for stopping at any time
- **Support resources** — Crisis support, facilitator contact
- **Data privacy** — All computations run locally (no cloud uploads)
- **Trauma-informed design** — Non-shaming language, plain explanations

#### 🔧 Technical Implementation
- **Split-step Fourier evolution** — O(Δt²) accuracy, unitary method
- **Complex absorbing potentials** — Prevent edge reflections
- **Norm conservation checks** — Inline validation (should be 1.0 ± 10⁻⁶)
- **Beautiful visualizations** — Seaborn-styled matplotlib plots

---

## New Dependencies

Added to `requirements.txt`:

```bash
ipywidgets>=8.0.0  # Interactive controls (sliders, checkboxes)
```

All other dependencies were already present (NumPy, Matplotlib, SciPy, Jupyter).

---

## Documentation Added

### 📄 `JUPYTER_QUICKSTART.md`

**Complete quick-start guide** covering:

1. **Installation** — Step-by-step setup (5 minutes)
2. **Launch options** — Jupyter Notebook, JupyterLab, VS Code
3. **Using the notebook** — Cell execution, interactive controls, exploration ideas
4. **What you'll see** — Interpretation of plots, norm conservation
5. **Advanced usage** — Code modification, exporting results (GIF, PNG, CSV)
6. **Troubleshooting** — Widget issues, animation problems, kernel crashes
7. **Next steps** — Command-line version, theory deep-dive, contributing
8. **Ethics & safety** — Opt-out, data privacy, support resources

**Target audience:** First-time users, workshop participants, self-guided learners

### 🐍 `examples/generate_sample_outputs.py`

**Utility script** to generate reference images:

- `evolution_sequence.png` — 5 snapshots showing wavefunction evolution
- `interference_pattern.png` — Final state with detection screen zoom
- `potential_barrier.png` — Visualization of double-slit potential

**Usage:**

```bash
python examples/generate_sample_outputs.py
```

Creates plots in `examples/sample_outputs/` for use in documentation.

---

## Updated Documentation

### 📖 `README.md`

Added prominent section highlighting interactive notebook:

```markdown
### 🎮 Interactive Jupyter Notebook (Recommended!)

**Best for:** Visual learners, workshops, parameter exploration

Features:
- 🎛️ Interactive sliders (adjust parameters in real-time)
- 🎬 Live animations (watch wavefunction evolution)
- 📚 Educational content (physics, numerical methods)
- 🧪 Guided experiments (double-slit vs single-slit)
```

Reorganized quick-start to prioritize notebook for most users.

### 📂 `examples/README.md`

Added comprehensive notebook section:

- Feature list (interactive widgets, animations, educational markdown)
- Quick start instructions
- Target audience description
- Comparison with command-line version

---

## How to Use

### For End Users

**1. Install dependencies:**

```bash
pip install -r requirements.txt
```

**2. Launch notebook:**

```bash
jupyter notebook examples/double_slit_notebook.ipynb
```

**3. Run all cells:**

- Click "Cell" → "Run All"
- Or press `Shift + Enter` repeatedly

**4. Explore parameters:**

- Move sliders to change slit separation, width, momentum
- Click "Run Simulation" to see results
- Watch animation or view static plot

**Estimated time:** 30-45 minutes (interactive exploration)

### For Facilitators

**Workshop structure:**

1. **Introduction (10 min)** — Show first few markdown cells, discuss wave-particle duality
2. **Live demo (15 min)** — Run simulation with default parameters, explain plots
3. **Guided exploration (20 min)** — Students adjust sliders, observe pattern changes
4. **Discussion (10 min)** — Reflection questions, conceptual wrap-up

**See:** `facilitator/facilitator_script.md` for detailed guidance

### For Developers

**Customize simulations:**

- Edit code cells to modify potential, boundary conditions, evolution method
- Add new visualizations (3D plots, phase space, uncertainty)
- Create pedagogical variations (triple-slit, diffraction grating)
- Submit PRs following `CONTRIBUTING.md` guidelines

---

## Comparison: Notebook vs Command-Line

| Feature | Jupyter Notebook | Command-Line Script |
|---------|------------------|---------------------|
| **Best for** | Visual learning, workshops | Production runs, automation |
| **Interaction** | Real-time sliders | Argparse CLI flags |
| **Visualization** | Inline animations | Saved PNG files |
| **Explanation** | Rich markdown cells | CLI help text |
| **Parameter exploration** | Interactive (instant feedback) | Manual (re-run script) |
| **Reproducibility** | Cell execution order matters | Single command |
| **Automation** | Not recommended | Ideal (shell scripts, HPC) |
| **Accessibility** | Screen reader support | Terminal only |

**Recommendation:**
- Use **notebook** for learning, teaching, exploration
- Use **script** for parameter sweeps, batch jobs, CI/CD

---

## Key Features

### 1. Real-Time Parameter Exploration

**Sliders for:**
- Slit separation (1.0 - 6.0)
- Slit width (0.2 - 2.0)
- Initial momentum (10.0 - 40.0)
- Wave packet width (0.2 - 1.0)
- Animation frames (50 - 400)

**Immediate visual feedback** — See how parameters affect interference pattern

### 2. Live Animation

**Frame-by-frame evolution:**
- Wavefunction starts on left side
- Propagates toward double-slit barrier
- Splits into two waves at slits
- Interferes constructively and destructively
- Forms alternating bright/dark bands

**Norm conservation plot** — Bottom panel shows ∫|Ψ|² dx ≈ 1.0 throughout

### 3. Guided Experiments

**Built-in comparisons:**
- Double-slit vs single-slit (interference vs diffraction)
- Wide slits vs narrow slits (diffraction angle)
- High momentum vs low momentum (fringe spacing)

**Reflection questions** — Conceptual understanding checks after experiments

### 4. Beautiful Visualizations

**Plot features:**
- Seaborn styling (professional appearance)
- Color-coded elements (blue = probability, red = real part, gray = barrier)
- Grid overlays (easy to read values)
- Legends and labels (self-documenting)
- High-resolution exports (300 DPI)

---

## Accessibility

### Screen Reader Support

**Notebook structure:**
- Descriptive heading hierarchy (h1 → h2 → h3)
- Alt text on figures (via aria-label in HTML export)
- Plain language explanations (no jargon without definition)

**Interactive widgets:**
- Keyboard navigation (Tab to cycle, arrow keys to adjust)
- ARIA labels on sliders (screen readers announce values)

### Visual Accommodations

**Plot features:**
- High contrast colors (WCAG AA compliant)
- Large fonts (11-14pt default)
- Line width adjustments (lw=2 for visibility)

**Notebook settings:**
- Adjustable cell width (Jupyter config)
- Zoom support (browser native)
- Dark mode compatible (matplotlib style can be changed)

---

## Ethics & Safety

### Opt-Out Language

**First cell states:**

> This simulation is designed for educational purposes in trauma-informed environments. If you experience anxiety, confusion, or distress:
>
> - You may stop at any time — No penalties, no judgment
> - Skip technical sections — Focus on visualizations only
> - Reach out for support — Contact facilitator or org inbox

### Support Resources

**Every major section includes:**
- 988 Lifeline link (988lifeline.org)
- Org inbox contact (see README.md)
- Facilitator availability statement

### Data Privacy

**Notebook runs 100% locally:**
- No cloud uploads (all computation on user's machine)
- No personal data collected (no analytics, tracking, or logging)
- Outputs belong to user (MIT License for code, CC BY-SA 4.0 for content)

---

## Future Enhancements

### Short-Term (1-2 weeks)

- [ ] Add 3D visualization option (surface plot of |Ψ|²)
- [ ] Create video walkthrough (screen recording with narration)
- [ ] Generate sample outputs (run `generate_sample_outputs.py`)
- [ ] Add Spanish translation (translated markdown cells)

### Medium-Term (1-3 months)

- [ ] Create additional notebooks (triple-slit, diffraction grating, quantum tunneling)
- [ ] Add phase space visualization (position-momentum Wigner function)
- [ ] Implement parameter sweeps (automated exploration with result table)
- [ ] Add Binder link (cloud-based Jupyter for zero-install access)

### Long-Term (3-6 months)

- [ ] Develop Jupyter Book (multi-chapter interactive textbook)
- [ ] Create assessments (auto-graded exercises with feedback)
- [ ] Add simulation challenges (open-ended problems with hints)
- [ ] Port to JupyterLite (browser-only, no server required)

---

## License

**Code (Python cells):** MIT License

**Educational content (Markdown cells):** CC BY-SA 4.0

**You may:**
- Use in teaching, research, personal learning
- Modify and remix (share under same license)
- Redistribute with attribution

**Attribution:**

```
CN-003.2a.1 Quantum Interference Interactive Notebook
Concordance Education Working Group
https://github.com/[org]/CN-003.2a.1
Licensed under MIT License (code) and CC BY-SA 4.0 (content)
```

---

## Questions & Support

### Technical Issues

- **Widget not appearing:** Run `jupyter nbextension enable --py widgetsnbextension`
- **Animation not playing:** Change `to_jshtml()` to `to_html5_video()` in code
- **Kernel crash:** Reduce animation frames or grid resolution

### Conceptual Questions

- **Physics:** See `facilitator/facilitator_script.md` for detailed explanations
- **Numerical methods:** See README.md "Implementation Details" section
- **Interpretation:** Contact facilitator or org inbox

### Getting Help

- **GitHub Issues:** `.github/ISSUE_TEMPLATE/support_request.md`
- **Email:** Org inbox (see README.md)
- **Crisis support:** 988 Lifeline (988lifeline.org)

---

## Success Metrics

After using this notebook, learners should be able to:

- [ ] Explain wave-particle duality in their own words
- [ ] Identify constructive and destructive interference in plots
- [ ] Predict how changing parameters affects fringe spacing
- [ ] Recognize the role of norm conservation in validating numerics
- [ ] Describe the split-step Fourier method at a high level
- [ ] Run simulations independently and interpret results

**Estimated mastery time:** 2-3 hours (notebook + follow-up reading)

---

## Acknowledgments

This notebook builds on:

- **Split-step Fourier method:** Press et al., "Numerical Recipes" (1992)
- **Jupyter ecosystem:** Pérez & Granger, "IPython: A System for Interactive Scientific Computing" (2007)
- **ipywidgets library:** Jupyter Development Team
- **Trauma-informed pedagogy:** SAMHSA guidelines, CN-003.2a.1 ethics framework

**Special thanks to:**
- Facilitators who tested early versions
- Students who provided feedback on clarity
- Accessibility reviewers (screen reader testing)

---

**Ready to explore quantum interference interactively! 🌊✨**

*Last updated: November 19, 2025*  
*Part of CN-003.2a.1 Quantum Interference Educational Module*  
*Concordance Education Working Group*
