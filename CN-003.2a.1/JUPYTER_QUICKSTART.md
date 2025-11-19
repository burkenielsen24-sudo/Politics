# 🚀 Jupyter Notebook Quick Start

**Get started with interactive quantum simulations in 5 minutes!**

---

## 📦 Installation

### Step 1: Clone or Download Repository

```bash
cd c:\Users\Owner\Desktop\Burke\Employment\Politics\
cd CN-003.2a.1
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**What gets installed:**
- NumPy (array operations, FFT)
- Matplotlib (visualizations)
- SciPy (signal processing)
- Jupyter (notebook interface)
- ipywidgets (interactive controls)

**Estimated time:** 1-2 minutes

---

## 🎬 Launch Notebook

### Option 1: Jupyter Notebook (Classic Interface)

```bash
jupyter notebook examples/double_slit_notebook.ipynb
```

**Opens in browser** at `http://localhost:8888`

### Option 2: JupyterLab (Modern Interface)

```bash
pip install jupyterlab
jupyter lab examples/double_slit_notebook.ipynb
```

**Better for:** Multi-file editing, terminal access, extensions

### Option 3: VS Code (Integrated)

1. Install "Jupyter" extension in VS Code
2. Open `examples/double_slit_notebook.ipynb`
3. Click "Run All" or run cells individually

---

## 🎮 Using the Notebook

### First Run: Execute All Cells

**Method 1: Menu bar**
- Click "Cell" → "Run All"

**Method 2: Keyboard shortcut**
- Press `Shift + Enter` repeatedly (runs one cell, moves to next)
- Press `Ctrl + Enter` (runs cell, stays in place)

**Expected behavior:**
1. Libraries import (~5 seconds)
2. Functions defined (instant)
3. Interactive widget appears (sliders + button)
4. Move sliders → Click "Run Simulation" → Watch animation!

### Interactive Controls

**Sliders:**
- **Slit Separation** (1.0 - 6.0) — Distance between slits
- **Slit Width** (0.2 - 2.0) — Width of each opening
- **Initial Momentum** (10.0 - 40.0) — Wave packet speed
- **Wave Packet Width** (0.2 - 1.0) — Initial spread
- **Animation Frames** (50 - 400) — Longer = smoother

**Checkbox:**
- **Show Animation** — Toggle between animation and static plot

### Exploration Ideas

**Experiment 1: Fringe Spacing**
1. Set slit separation = 2.0 → Run
2. Set slit separation = 4.0 → Run
3. Compare: Larger separation → Closer fringes

**Experiment 2: Diffraction**
1. Set slit width = 0.3 → Run (narrow slits)
2. Set slit width = 1.5 → Run (wide slits)
3. Compare: Narrower slits → More spreading

**Experiment 3: Wavelength**
1. Set momentum = 15.0 → Run (low momentum, long wavelength)
2. Set momentum = 35.0 → Run (high momentum, short wavelength)
3. Compare: Higher momentum → More fringes

---

## 📊 What You'll See

### Top Plot: Wavefunction Evolution

- **Blue line:** Probability density |Ψ|² (where particle is likely to be)
- **Red dashed line:** Real part of wavefunction (oscillating)
- **Gray region:** Double-slit barrier (opaque except at slits)

**Watch for:**
- Wave packet moving from left to right
- Splitting into two waves at the slits
- Interference pattern forming after the slits
- Alternating bright (constructive) and dark (destructive) bands

### Bottom Plot: Norm Conservation

- **Green line:** Integral of |Ψ|² over all space
- **Black dashed line:** Ideal value (1.0)

**Should stay at 1.0 ± 10⁻⁶** → Validates numerical accuracy

If norm drifts significantly:
- Grid resolution too low (increase N)
- Time step too large (decrease dt)
- Boundary reflections (increase CAP strength)

---

## 🧪 Advanced Usage

### Modify Code Cells

You can edit any code cell to customize the simulation:

**Example: Change domain size**

```python
# In the run_simulation() function, find:
L = 40.0  # Domain size

# Change to:
L = 60.0  # Larger domain (more space after slits)
```

**Example: Add custom potential**

```python
# After creating V_barrier, add:
V_bump = 50.0 * np.exp(-(x - 25.0)**2 / 2.0)  # Gaussian bump
V_total = V_barrier + V_cap + V_bump
```

### Export Results

**Save animation as GIF:**

```python
# After creating anim, add:
from matplotlib.animation import PillowWriter
writer = PillowWriter(fps=20)
anim.save('double_slit.gif', writer=writer)
```

**Save final plot as PNG:**

```python
plt.savefig('interference_pattern.png', dpi=300, bbox_inches='tight')
```

**Export data as CSV:**

```python
import pandas as pd
df = pd.DataFrame({'x': x, 'probability': np.abs(psi_final)**2})
df.to_csv('final_state.csv', index=False)
```

---

## 🛠️ Troubleshooting

### Issue: Widgets don't appear

**Solution 1: Enable widget extension**

```bash
jupyter nbextension enable --py widgetsnbextension
```

**Solution 2: Use JupyterLab extension**

```bash
jupyter labextension install @jupyter-widgets/jupyterlab-manager
```

### Issue: Animation doesn't play

**Solution: Use HTML5 video instead**

In the `run_simulation()` function, change:

```python
return HTML(anim.to_jshtml())
```

to:

```python
return HTML(anim.to_html5_video())
```

### Issue: "ModuleNotFoundError: No module named 'ipywidgets'"

**Solution: Install ipywidgets**

```bash
pip install ipywidgets
```

### Issue: Kernel crashes or freezes

**Possible causes:**
- Too many animation frames (reduce to 100-150)
- Grid too large (N > 2048)
- Insufficient RAM (close other programs)

**Solution: Restart kernel**
- Menu: "Kernel" → "Restart & Clear Output"
- Re-run cells from top

---

## 📚 Next Steps

### After completing the notebook:

1. **Try command-line version:**
   ```bash
   python examples/double_slit_safe.py --dry-run
   ```

2. **Read theory deep-dive:**
   - See `facilitator/facilitator_script.md` for physics explanations
   - See `README.md` for numerical methods details

3. **Contribute examples:**
   - Add new potentials (triple-slit, diffraction grating)
   - Create pedagogical variations
   - Submit PR following `CONTRIBUTING.md`

4. **Run workshops:**
   - See `facilitator/facilitator_script.md` for guidance
   - Use notebook as interactive demo
   - Follow trauma-informed practices in `facilitator/accessibility_notes.md`

---

## 🛡️ Ethics & Safety

### Opt-Out Statement

**You may stop using this notebook at any time** for any reason without penalty or judgment.

If you experience:
- Technical frustration or confusion
- Anxiety about quantum mechanics concepts
- Discomfort with mathematical content

**Actions you can take:**
- Close the notebook (no save required)
- Skip to visualizations only (don't run code cells)
- Contact facilitator or support (988lifeline.org)

### Data Privacy

- **All computations run locally** (no cloud uploads)
- **No personal data collected** from notebook usage
- **Outputs are yours** to share or keep private

### Support Resources

- **Technical help:** Org inbox (see main README.md)
- **Crisis support:** 988 Lifeline (988lifeline.org)
- **Facilitator:** Contact workshop leader

---

## 📄 License

**Code:** MIT License (see LICENSE file)

**Educational content:** CC BY-SA 4.0

**You may:**
- Use for teaching, research, personal learning
- Modify and remix (share under same license)
- Share with attribution

**Attribution:**

```
CN-003.2a.1 Quantum Interference Educational Module
Interactive Jupyter Notebook
Concordance Education Working Group
https://github.com/[org]/CN-003.2a.1
```

---

## ✅ Success Checklist

- [ ] Installed dependencies (`pip install -r requirements.txt`)
- [ ] Launched Jupyter Notebook
- [ ] Ran all cells successfully
- [ ] Saw interactive sliders and animation
- [ ] Observed interference pattern formation
- [ ] Verified norm conservation (≈ 1.0)
- [ ] Tried adjusting parameters
- [ ] Compared double-slit vs single-slit
- [ ] Understood wave-particle duality concept

**Time to complete:** 30-45 minutes (interactive exploration)

---

**Questions? Issues?**

Open an issue at `.github/ISSUE_TEMPLATE/support_request.md` or contact org inbox.

**Happy exploring! 🌊✨**

---

*Last updated: November 19, 2025*  
*Part of CN-003.2a.1 Quantum Interference Educational Module*  
*Concordance Education Working Group*
