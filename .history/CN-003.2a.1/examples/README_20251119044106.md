# Examples Directory

This directory contains safe, runnable quantum interference simulations with runtime guards.

## Available Examples

### 📓 `double_slit_notebook.ipynb` (Interactive)

**Jupyter notebook with rich visualizations and interactive parameter exploration.**

**Features:**
- 🎮 Interactive widgets (sliders for parameters)
- 📊 Live animations of wavefunction evolution
- 📚 Educational markdown cells (physics background, numerical methods)
- 🎯 Guided experiments (compare double-slit vs single-slit)
- ✅ Inline norm conservation checks
- 🎨 Beautiful matplotlib visualizations

**Quick Start:**

```bash
# Install Jupyter + dependencies
pip install -r requirements.txt

# Launch notebook
jupyter notebook examples/double_slit_notebook.ipynb
```

**What you'll see:**
- Wavefunction propagating through double slits
- Real-time interference pattern formation
- Parameter exploration (slit separation, width, momentum)
- Comparison of double-slit vs single-slit patterns

**Target audience:** Undergraduate physics students, computational science learners

---

### 🐍 `double_slit_safe.py` (Command-Line)

Safe double-slit quantum interference simulation with:
- **Default to dry-run** (small grid, short steps)
- **Runtime guards** (norm conservation checks, fail-fast)
- **CAP boundaries** (complex absorbing potentials to prevent edge reflections)
- **Reproducible** (seeded RNG for example outputs)

**Usage:**

```bash
# Safe default (always test this first)
python double_slit_safe.py --dry-run

# Production mode (explicit opt-in required)
python double_slit_safe.py --allow-production --N 8192 --dt 0.0005 --steps 20000

# Save output plots (only in production mode)
python double_slit_safe.py --allow-production --save-output
```

**Expected output (dry-run):**

```
✅ DRY-RUN MODE (safe defaults)

Parameters: N=512, dt=0.001, steps=100, seed=42
Estimated runtime: ~0.0s on typical hardware

🔧 Grid: 512x512, dx=0.0195, dt=0.001000, steps=100
✅ Initial norm: 1.000000
   Step 0/100: norm=1.000000
   Step 10/100: norm=1.000001
   Step 20/100: norm=0.999999
   ...
✅ Final norm: 1.000001 (drift: 1.00e-06)

✅ Simulation complete!
   (Dry-run mode: no outputs saved)
   To run full simulation: add --allow-production flag
```

## Sample Outputs

Reference outputs will be saved to `sample_outputs/` when running with `--save-output` flag.

**To generate:**

```bash
python double_slit_safe.py --allow-production --N 4096 --steps 10000 --save-output
```

This will create:
- `sample_outputs/double_slit_result.png` — Probability density and barrier visualization

## Adding New Examples

When adding a new simulation script:

1. **Implement safe defaults:**
   ```python
   parser.add_argument('--dry-run', action='store_true', default=True)
   parser.add_argument('--allow-production', action='store_true', default=False)
   ```

2. **Add runtime guards:**
   ```python
   def check_norm(psi, dx, dy, initial_norm, step, tolerance=1e-6):
       # Fail-fast if norm drifts beyond tolerance
       ...
   ```

3. **Add license header:**
   ```python
   """
   script_name.py
   Brief description.
   
   License: MIT (see LICENSE)
   """
   ```

4. **Add smoke test** in `tests/test_smoke.py`:
   ```python
   def test_new_script_dry_run():
       result = subprocess.run([sys.executable, "examples/new_script.py", "--dry-run"], ...)
       assert result.returncode == 0
   ```

5. **Submit PR** with ethical risk note and two reviewers.

## License

All scripts in this directory are licensed under **MIT License** (see `../LICENSE`).
