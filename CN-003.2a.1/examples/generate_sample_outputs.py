#!/usr/bin/env python3
"""
Generate sample output images for documentation.

This script runs the double-slit simulation and saves representative
plots to examples/sample_outputs/ for use in README.md, tutorials, etc.

Usage:
    python generate_sample_outputs.py
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Import simulation functions from double_slit_safe
import sys
sys.path.insert(0, str(Path(__file__).parent))
from double_slit_safe import (
    create_double_slit_potential,
    complex_absorbing_potential,
    initial_wavepacket,
    split_step_evolution,
    check_norm
)


def generate_samples():
    """Generate sample output images."""
    print("🎨 Generating sample outputs...")
    
    # Create output directory
    output_dir = Path(__file__).parent / "sample_outputs"
    output_dir.mkdir(exist_ok=True)
    
    # Simulation parameters
    L = 40.0
    N = 1024
    dt = 0.005
    num_steps = 200
    x = np.linspace(0, L, N)
    dx = x[1] - x[0]
    
    # Create potential
    V_barrier = create_double_slit_potential(
        x, barrier_position=L/2, barrier_width=0.5,
        slit_separation=3.0, slit_width=0.8
    )
    V_cap = complex_absorbing_potential(x, L, cap_width=3.0, cap_strength=0.01)
    V_total = V_barrier + V_cap
    
    # Initial state
    x0 = L / 4
    k0 = 20.0
    psi = initial_wavepacket(x, x0, k0, sigma=0.5)
    
    # Evolve
    print(f"   Running simulation: N={N}, steps={num_steps}")
    psi_snapshots = [psi.copy()]
    snapshot_times = [0, 50, 100, 150, 200]
    
    for step in range(1, num_steps + 1):
        psi = split_step_evolution(psi, V_total, dt, dx)
        if step in snapshot_times:
            psi_snapshots.append(psi.copy())
    
    print("   ✅ Simulation complete")
    
    # Generate plots
    print("   📊 Creating plots...")
    
    # Plot 1: Evolution sequence (5 snapshots)
    fig, axes = plt.subplots(5, 1, figsize=(14, 12))
    
    for i, (ax, psi_snap, t) in enumerate(zip(axes, psi_snapshots, [0, 0.25, 0.5, 0.75, 1.0])):
        prob = np.abs(psi_snap)**2
        ax.plot(x, prob, 'b-', lw=2)
        ax.fill_between(x, 0, V_barrier / np.max(V_barrier) * np.max(prob) * 0.5,
                        alpha=0.3, color='gray')
        ax.set_ylabel('|Ψ|²', fontsize=11)
        ax.set_xlim(0, L)
        ax.set_ylim(0, np.max(prob) * 1.1)
        ax.grid(True, alpha=0.3)
        ax.text(0.02, 0.85, f't = {t:.2f}', transform=ax.transAxes,
               fontsize=12, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        if i < 4:
            ax.set_xticklabels([])
    
    axes[-1].set_xlabel('Position x', fontsize=12)
    fig.suptitle('Wavefunction Evolution Through Double Slit', 
                 fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(output_dir / 'evolution_sequence.png', dpi=150, bbox_inches='tight')
    print(f"   ✅ Saved: evolution_sequence.png")
    plt.close()
    
    # Plot 2: Final interference pattern (detailed)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    psi_final = psi_snapshots[-1]
    prob_final = np.abs(psi_final)**2
    
    # Full domain
    ax1.plot(x, prob_final, 'b-', lw=2, label='Probability density |Ψ|²')
    ax1.fill_between(x, 0, V_barrier / np.max(V_barrier) * np.max(prob_final) * 0.5,
                     alpha=0.3, color='gray', label='Double-slit barrier')
    ax1.set_xlabel('Position x', fontsize=12)
    ax1.set_ylabel('Probability Density', fontsize=12)
    ax1.set_title('Final State: Interference Pattern', fontsize=14, fontweight='bold')
    ax1.legend(loc='upper right', fontsize=11)
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0, L)
    
    # Zoom on detection screen
    screen_region = x > 30
    x_screen = x[screen_region]
    prob_screen = prob_final[screen_region]
    
    ax2.plot(x_screen, prob_screen, 'b-', lw=3)
    ax2.fill_between(x_screen, 0, prob_screen, alpha=0.4, color='blue')
    ax2.set_xlabel('Position on Detection Screen', fontsize=12)
    ax2.set_ylabel('Probability Density', fontsize=12)
    ax2.set_title('Detection Screen (Zoomed): Interference Fringes', 
                  fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim(30, L)
    
    # Mark bright fringes
    from scipy.signal import find_peaks
    peaks, _ = find_peaks(prob_screen, height=0.01, distance=10)
    if len(peaks) > 0:
        ax2.plot(x_screen[peaks], prob_screen[peaks], 'ro', ms=8, 
                label=f'{len(peaks)} bright fringes')
        ax2.legend(fontsize=11)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'interference_pattern.png', dpi=150, bbox_inches='tight')
    print(f"   ✅ Saved: interference_pattern.png")
    plt.close()
    
    # Plot 3: Potential visualization
    fig, ax = plt.subplots(figsize=(14, 6))
    
    V_display = V_barrier.copy()
    V_display[V_display == 0] = np.nan  # Make zero regions transparent
    
    ax.plot(x, V_display / 1e6, 'k-', lw=3, label='Barrier potential')
    ax.axhline(y=0, color='gray', linestyle='--', lw=1, alpha=0.5)
    ax.fill_between(x, 0, V_display / 1e6, alpha=0.3, color='black')
    
    # Mark slits
    slit_centers = [L/2 - 1.5, L/2 + 1.5]
    for sc in slit_centers:
        ax.axvline(x=sc, color='red', linestyle=':', lw=2, alpha=0.7)
        ax.text(sc, 0.5, 'Slit', ha='center', fontsize=11, color='red',
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    ax.set_xlabel('Position x', fontsize=12)
    ax.set_ylabel('Potential Energy (×10⁶)', fontsize=12)
    ax.set_title('Double-Slit Potential Barrier', fontsize=14, fontweight='bold')
    ax.legend(loc='upper right', fontsize=11)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, L)
    ax.set_ylim(-0.1, 1.2)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'potential_barrier.png', dpi=150, bbox_inches='tight')
    print(f"   ✅ Saved: potential_barrier.png")
    plt.close()
    
    print("\n✅ All sample outputs generated!")
    print(f"   Location: {output_dir.resolve()}")
    print("\nGenerated files:")
    print("   - evolution_sequence.png (5 snapshots of wavefunction evolution)")
    print("   - interference_pattern.png (final state with detection screen zoom)")
    print("   - potential_barrier.png (double-slit potential visualization)")


if __name__ == "__main__":
    generate_samples()
