#!/usr/bin/env python3
"""
double_slit_safe.py

Safe double-slit quantum interference simulation with runtime guards.

Features:
- Defaults to --dry-run (small grid, short steps)
- Requires --allow-production for resource-intensive runs
- Implements norm conservation checks and fail-fast on instability
- Uses complex absorbing potential (CAP) to prevent edge reflections
- Provides reproducible seeded examples

Usage:
    python double_slit_safe.py --dry-run                    # Safe default
    python double_slit_safe.py --allow-production --N 8192  # Full run

License: MIT (see LICENSE)
"""

import argparse
import sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Safe defaults
DEFAULT_DRY_RUN = True
DEFAULT_N = 512           # Small grid for dry-run
DEFAULT_DT = 0.001        # Timestep
DEFAULT_STEPS = 100       # Short run
DEFAULT_SEED = 42         # Reproducible

PRODUCTION_N = 8192       # Large grid
PRODUCTION_DT = 0.0005    # Smaller timestep
PRODUCTION_STEPS = 20000  # Long run

NORM_TOLERANCE = 1e-6     # Fail if norm drifts beyond this


def gaussian_wavepacket(x, y, x0, y0, kx, ky, sigma):
    """Create a Gaussian wavepacket centered at (x0, y0) with momentum (kx, ky)."""
    return np.exp(-((x - x0)**2 + (y - y0)**2) / (2 * sigma**2)) * np.exp(1j * (kx * x + ky * y))


def complex_absorbing_potential(x, y, L, cap_width, cap_strength):
    """
    Create a complex absorbing potential (CAP) near boundaries.
    
    CAP prevents spurious reflections by absorbing wavefunction amplitude
    near edges using an imaginary potential.
    """
    cap = np.zeros_like(x, dtype=complex)
    
    # Left/right boundaries
    left_mask = x < cap_width
    right_mask = x > (L - cap_width)
    cap[left_mask] -= 1j * cap_strength * ((cap_width - x[left_mask]) / cap_width)**2
    cap[right_mask] -= 1j * cap_strength * ((x[right_mask] - (L - cap_width)) / cap_width)**2
    
    # Top/bottom boundaries
    bottom_mask = y < cap_width
    top_mask = y > (L - cap_width)
    cap[bottom_mask] -= 1j * cap_strength * ((cap_width - y[bottom_mask]) / cap_width)**2
    cap[top_mask] -= 1j * cap_strength * ((y[top_mask] - (L - cap_width)) / cap_width)**2
    
    return cap


def double_slit_potential(x, y, slit_x, slit_sep, slit_width, barrier_height):
    """Create double-slit barrier potential."""
    V = np.zeros_like(x)
    
    # Barrier region
    barrier_mask = np.abs(x - slit_x) < 0.5
    V[barrier_mask] = barrier_height
    
    # Carve out slits
    slit1_center = y.mean() - slit_sep / 2
    slit2_center = y.mean() + slit_sep / 2
    
    slit1_mask = (np.abs(x - slit_x) < 0.5) & (np.abs(y - slit1_center) < slit_width / 2)
    slit2_mask = (np.abs(x - slit_x) < 0.5) & (np.abs(y - slit2_center) < slit_width / 2)
    
    V[slit1_mask] = 0
    V[slit2_mask] = 0
    
    return V


def check_norm(psi, dx, dy, initial_norm, step, tolerance=NORM_TOLERANCE):
    """Check wavefunction normalization and fail fast if drift exceeds tolerance."""
    current_norm = np.sum(np.abs(psi)**2) * dx * dy
    drift = abs(current_norm - initial_norm)
    
    if drift > tolerance:
        print(f"\n❌ ERROR: Norm drift {drift:.2e} exceeds tolerance {tolerance:.2e} at step {step}")
        print(f"   Initial norm: {initial_norm:.6f}")
        print(f"   Current norm: {current_norm:.6f}")
        print("\n   Possible causes:")
        print("   - Timestep too large (reduce --dt)")
        print("   - Grid too coarse (increase --N)")
        print("   - CAP too weak (adjust cap_strength)")
        sys.exit(1)
    
    return current_norm


def simulate_double_slit(N, dt, steps, seed=None, dry_run=True, save_output=False):
    """
    Run double-slit simulation with safety checks.
    
    Parameters:
    - N: Grid size (N x N)
    - dt: Timestep
    - steps: Number of evolution steps
    - seed: Random seed for reproducibility
    - dry_run: If True, skip plot saving
    - save_output: If True and not dry_run, save plots
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Domain setup
    L = 10.0
    x = np.linspace(0, L, N)
    y = np.linspace(0, L, N)
    X, Y = np.meshgrid(x, y)
    dx = x[1] - x[0]
    dy = y[1] - y[0]
    
    print(f"🔧 Grid: {N}x{N}, dx={dx:.4f}, dt={dt:.6f}, steps={steps}")
    
    # Initial wavepacket
    x0, y0 = 2.0, L / 2
    kx, ky = 20.0, 0.0
    sigma = 0.5
    psi = gaussian_wavepacket(X, Y, x0, y0, kx, ky, sigma)
    
    # Potentials
    V_barrier = double_slit_potential(X, Y, slit_x=5.0, slit_sep=1.5, slit_width=0.4, barrier_height=100.0)
    V_cap = complex_absorbing_potential(X, Y, L, cap_width=1.0, cap_strength=0.5)
    V = V_barrier + V_cap
    
    # Initial norm
    initial_norm = np.sum(np.abs(psi)**2) * dx * dy
    print(f"✅ Initial norm: {initial_norm:.6f}")
    
    # Time evolution (split-step method)
    for step in range(steps):
        # Kinetic (momentum space)
        psi_k = np.fft.fft2(psi)
        kx_vec = 2 * np.pi * np.fft.fftfreq(N, dx)
        ky_vec = 2 * np.pi * np.fft.fftfreq(N, dy)
        KX, KY = np.meshgrid(kx_vec, ky_vec)
        K2 = KX**2 + KY**2
        
        psi_k *= np.exp(-1j * 0.5 * K2 * dt)
        psi = np.fft.ifft2(psi_k)
        
        # Potential (position space)
        psi *= np.exp(-1j * V * dt)
        
        # Norm check every 10% of steps
        if step % max(1, steps // 10) == 0:
            current_norm = check_norm(psi, dx, dy, initial_norm, step)
            print(f"   Step {step}/{steps}: norm={current_norm:.6f}")
    
    # Final check
    final_norm = check_norm(psi, dx, dy, initial_norm, steps)
    print(f"✅ Final norm: {final_norm:.6f} (drift: {abs(final_norm - initial_norm):.2e})")
    
    # Visualization
    if not dry_run and save_output:
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        
        axes[0].imshow(np.abs(psi)**2, extent=[0, L, 0, L], origin='lower', cmap='viridis')
        axes[0].set_title('Probability Density |ψ|²')
        axes[0].set_xlabel('x')
        axes[0].set_ylabel('y')
        
        axes[1].imshow(V_barrier, extent=[0, L, 0, L], origin='lower', cmap='gray')
        axes[1].set_title('Double-Slit Barrier')
        axes[1].set_xlabel('x')
        axes[1].set_ylabel('y')
        
        plt.tight_layout()
        output_path = Path('examples/sample_outputs/double_slit_result.png')
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(output_path, dpi=150)
        print(f"💾 Saved output to {output_path}")
    
    return psi, X, Y, V


def main():
    parser = argparse.ArgumentParser(
        description="Safe double-slit quantum simulation with runtime guards",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python double_slit_safe.py --dry-run                          # Safe default
  python double_slit_safe.py --allow-production --N 4096       # Medium run
  python double_slit_safe.py --allow-production --N 8192 --steps 20000  # Full run
        """
    )
    
    parser.add_argument('--dry-run', action='store_true', default=True,
                        help='Run with safe defaults (default: True)')
    parser.add_argument('--allow-production', action='store_true', default=False,
                        help='Enable production mode (large grids, long runs)')
    parser.add_argument('--N', type=int, default=None,
                        help=f'Grid size (default: {DEFAULT_N} for dry-run, {PRODUCTION_N} for production)')
    parser.add_argument('--dt', type=float, default=None,
                        help=f'Timestep (default: {DEFAULT_DT} for dry-run, {PRODUCTION_DT} for production)')
    parser.add_argument('--steps', type=int, default=None,
                        help=f'Number of steps (default: {DEFAULT_STEPS} for dry-run, {PRODUCTION_STEPS} for production)')
    parser.add_argument('--seed', type=int, default=DEFAULT_SEED,
                        help=f'Random seed for reproducibility (default: {DEFAULT_SEED})')
    parser.add_argument('--save-output', action='store_true', default=False,
                        help='Save output plots (only in production mode)')
    
    args = parser.parse_args()
    
    # Determine mode
    if args.allow_production:
        dry_run = False
        N = args.N or PRODUCTION_N
        dt = args.dt or PRODUCTION_DT
        steps = args.steps or PRODUCTION_STEPS
        print("⚠️  PRODUCTION MODE ENABLED")
    else:
        dry_run = True
        N = args.N or DEFAULT_N
        dt = args.dt or DEFAULT_DT
        steps = args.steps or DEFAULT_STEPS
        print("✅ DRY-RUN MODE (safe defaults)")
    
    print(f"\nParameters: N={N}, dt={dt}, steps={steps}, seed={args.seed}")
    print(f"Estimated runtime: ~{steps * N**2 / 1e9:.1f}s on typical hardware\n")
    
    # Run simulation
    simulate_double_slit(N, dt, steps, seed=args.seed, dry_run=dry_run, save_output=args.save_output)
    
    print("\n✅ Simulation complete!")
    if dry_run:
        print("   (Dry-run mode: no outputs saved)")
    print("   To run full simulation: add --allow-production flag")


if __name__ == "__main__":
    main()
