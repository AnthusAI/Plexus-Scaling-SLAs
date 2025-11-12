#!/usr/bin/env python3
"""
Generate visualization images for the Marp presentation.
Run this script to create all images in the images/ directory.
"""

import matplotlib.pyplot as plt
import numpy as np
import os

# Create images directory
os.makedirs('images', exist_ok=True)

# Configure matplotlib for presentation
plt.rcParams['figure.figsize'] = (12, 7)
plt.rcParams['font.size'] = 14
plt.rcParams['axes.labelsize'] = 16
plt.rcParams['axes.titlesize'] = 18
plt.rcParams['xtick.labelsize'] = 14
plt.rcParams['ytick.labelsize'] = 14
plt.rcParams['legend.fontsize'] = 14

print("Generating visualization images...")

# Image 1: Stage 2 Throughput Only - showing manual step-ups
print("  - stage2-throughput.png")
fig, ax = plt.subplots(figsize=(6, 7))

# Stage 2: Manual step-ups as usage grows, spiky usage
stage2_days = np.linspace(0, 15, 150)
# Spiky usage that grows steadily
base_usage_2 = 24 + stage2_days * 4
stage2_usage = base_usage_2 + 5 * np.sin(stage2_days * 0.8) + 3 * np.random.randn(len(stage2_days))
stage2_usage = np.clip(stage2_usage, 20, 110)
# Capacity steps up manually: 40k -> 80k -> 120k
stage2_capacity = np.piecewise(stage2_days, 
    [stage2_days < 5, (stage2_days >= 5) & (stage2_days < 10), stage2_days >= 10],
    [40, 80, 120])

# Plot capacity limits
ax.plot(stage2_days, stage2_capacity, linewidth=3, color='#F39C12', 
        linestyle='--', label='Manual Step-ups', alpha=0.8)

# Plot actual usage (spiky)
ax.plot(stage2_days, stage2_usage, linewidth=2, color='#2C3E50', 
        label='Actual Usage', alpha=0.9)

ax.set_xlabel('Time', fontsize=14, fontweight='bold')
ax.set_ylabel('Throughput (thousands/day)', fontsize=14, fontweight='bold')
ax.set_title('Stage 2: Manual Scale-Out', fontsize=16, fontweight='bold', pad=20)
ax.legend(loc='upper left', framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--')
ax.set_ylim(0, 140)
ax.set_xticks([])  # Remove x-axis ticks for cleaner look

plt.tight_layout()
plt.savefig('images/stage2-throughput.png', dpi=150, bbox_inches='tight')
plt.close(fig)

# Image 2: Throughput Evolution - showing actual usage vs capacity limits
print("  - throughput-evolution.png")
fig, ax = plt.subplots(figsize=(12, 7))

# Stage 1: Fixed ceiling at 40k, actual usage ~24k with spikes
stage1_days = np.linspace(0, 10, 100)
stage1_capacity = np.ones_like(stage1_days) * 40
# Spiky usage around 24k
np.random.seed(42)
stage1_usage = 24 + 3 * np.sin(stage1_days * 1.2) + 2 * np.random.randn(len(stage1_days))
stage1_usage = np.clip(stage1_usage, 18, 38)  # Keep within reasonable bounds

# Stage 2: Manual step-ups as usage grows, spiky usage
stage2_days = np.linspace(10, 25, 150)
# Spiky usage that grows steadily
base_usage_2 = 24 + (stage2_days - 10) * 4
stage2_usage = base_usage_2 + 5 * np.sin(stage2_days * 0.8) + 3 * np.random.randn(len(stage2_days))
stage2_usage = np.clip(stage2_usage, 20, 110)
# Capacity steps up manually: 40k -> 80k -> 120k
stage2_capacity = np.piecewise(stage2_days, 
    [stage2_days < 15, (stage2_days >= 15) & (stage2_days < 20), stage2_days >= 20],
    [40, 80, 120])

# Stage 3: Fine-grained auto-scaling steps (Lambda), very spiky usage
stage3_days = np.linspace(25, 35, 100)
# Very spiky usage
base_usage_3 = 84 + (stage3_days - 25) * 3
stage3_usage = base_usage_3 + 12 * np.sin((stage3_days - 25) * 1.5) + 5 * np.random.randn(len(stage3_days))
stage3_usage = np.clip(stage3_usage, 70, 140)

# Lambda auto-scales in fine-grained discrete steps (much smaller than human steps)
# Create step function that follows usage closely with ~5k increments
stage3_capacity = np.zeros_like(stage3_usage)
for i, usage in enumerate(stage3_usage):
    # Round up to nearest 5k with 10k buffer
    stage3_capacity[i] = np.ceil((usage + 10) / 5) * 5

# Plot capacity limits
ax.plot(stage1_days, stage1_capacity, linewidth=3, color='#E74C3C', 
        linestyle='--', label='Stage 1: Capacity Limit (40k)', alpha=0.8)
ax.plot(stage2_days, stage2_capacity, linewidth=3, color='#F39C12', 
        linestyle='--', label='Stage 2: Manual Step-ups', alpha=0.8)
ax.plot(stage3_days, stage3_capacity, linewidth=3, color='#27AE60', 
        linestyle='--', label='Stage 3: Auto-scaling (fine-grained)', alpha=0.8, drawstyle='steps-post')

# Plot actual usage (spiky)
all_days = np.concatenate([stage1_days, stage2_days, stage3_days])
all_usage = np.concatenate([stage1_usage, stage2_usage, stage3_usage])
ax.plot(all_days, all_usage, linewidth=2, color='#2C3E50', 
        label='Actual Usage', alpha=0.9)

# Annotate current usage
ax.annotate('Current: ~24k/day', 
           xy=(5, 24), xytext=(5, 10),
           arrowprops=dict(arrowstyle='->', lw=2, color='#2C3E50'),
           fontsize=13, fontweight='bold', color='#2C3E50', ha='center')

# Mark stage transitions
ax.axvline(x=10, color='gray', linestyle=':', linewidth=1.5, alpha=0.5)
ax.text(10, 155, 'Stage 2', fontsize=12, ha='center', color='gray')
ax.axvline(x=25, color='gray', linestyle=':', linewidth=1.5, alpha=0.5)
ax.text(25, 155, 'Stage 3', fontsize=12, ha='center', color='gray')

# Annotate manual step-ups
ax.annotate('', xy=(15, 80), xytext=(15, 40),
           arrowprops=dict(arrowstyle='->', lw=2, color='#F39C12', linestyle='--'))
ax.text(15.5, 60, '24hr\nnotice', fontsize=10, color='#F39C12', va='center')

ax.annotate('', xy=(20, 120), xytext=(20, 80),
           arrowprops=dict(arrowstyle='->', lw=2, color='#F39C12', linestyle='--'))
ax.text(20.5, 100, '24hr\nnotice', fontsize=10, color='#F39C12', va='center')

# Annotate fine-grained auto-scaling
ax.text(30, 135, 'Fine-grained\nauto-scaling', fontsize=11, color='#27AE60', 
       ha='center', fontweight='bold')

ax.set_xlabel('Time', fontsize=16, fontweight='bold')
ax.set_ylabel('Daily Throughput (thousands of score results)', fontsize=16, fontweight='bold')
ax.set_title('Throughput Evolution: Actual Usage vs Capacity', fontsize=20, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, linestyle=':')
ax.legend(loc='upper left', fontsize=12)
ax.set_ylim(0, 170)
plt.tight_layout()
plt.savefig('images/throughput-evolution.png', dpi=150, bbox_inches='tight')
plt.close()

# Image 2: Auto-Scaling Comparison (K8s vs Lambda) - focused on response time
print("  - autoscaling-comparison.png")
fig, ax = plt.subplots(figsize=(12, 7))
time = np.linspace(0, 60, 300)

# Kubernetes: spikes then stabilizes (takes time to provision nodes)
k8s_latency = np.ones_like(time) * 25
spike_region = (time >= 15) & (time < 25)
k8s_latency[spike_region] = 25 + 40 * np.exp(-0.3 * (time[spike_region] - 15))
k8s_latency[(time >= 25) & (time <= 45)] = 28

# Lambda: stays nearly flat (instant per-request scaling)
lambda_latency = np.ones_like(time) * 8
lambda_latency[(time >= 15) & (time < 18)] = 8 + 4 * np.exp(-0.8 * (time[(time >= 15) & (time < 18)] - 15))
lambda_latency[(time >= 18) & (time <= 45)] = 9

ax.plot(time, k8s_latency, linewidth=4, color='#3498DB', label='Kubernetes', alpha=0.9)
ax.plot(time, lambda_latency, linewidth=4, color='#27AE60', label='Lambda', alpha=0.9)

# Mark the load spike region
ax.axvspan(15, 45, alpha=0.15, color='orange')
ax.text(30, 75, 'Load Spike', fontsize=14, fontweight='bold', 
       ha='center', color='orange')

ax.annotate('K8s: Brief spike\nduring scale-up', 
           xy=(18, 55), xytext=(25, 65),
           arrowprops=dict(arrowstyle='->', lw=2, color='#3498DB'),
           fontsize=13, fontweight='bold', color='#3498DB')

ax.annotate('Lambda: Instant\nresponse', 
           xy=(20, 10), xytext=(35, 18),
           arrowprops=dict(arrowstyle='->', lw=2, color='#27AE60'),
           fontsize=13, fontweight='bold', color='#27AE60')

ax.set_xlabel('Time (seconds)', fontsize=16, fontweight='bold')
ax.set_ylabel('Response Time (seconds)', fontsize=16, fontweight='bold')
ax.set_title('Auto-Scaling Response: K8s vs Lambda', fontsize=20, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, linestyle=':')
ax.legend(loc='upper right', fontsize=14, framealpha=0.9)
ax.set_ylim(0, 80)
plt.tight_layout()
plt.savefig('images/autoscaling-comparison.png', dpi=150, bbox_inches='tight')
plt.close()

print("\n✓ All images generated successfully in images/ directory")
print("\nNext steps:")
print("  1. Review slides.md")
print("  2. Generate HTML: marp slides.md -o presentation.html")
print("  3. Open presentation.html in your browser")
