import fastf1
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os

# Setup cache
os.makedirs('f1_cache', exist_ok=True)
fastf1.Cache.enable_cache('f1_cache')

# Load 2026 Austrian GP Qualifying
session = fastf1.get_session(2026, 'Austria', 'Q')
session.load()

# Get Russell's pole position lap
driver = 'RUS'
lap = session.laps.pick_drivers(driver).pick_fastest()
tel = lap.get_telemetry().add_distance()

# Lap time and sector times
lap_time = lap['LapTime']
s1 = lap['Sector1Time']
s2 = lap['Sector2Time']
s3 = lap['Sector3Time']

# Mini sector analysis
num_segments = 25
tel['Segment'] = pd.cut(tel['Distance'],
                         bins=num_segments,
                         labels=range(num_segments))

segment_speeds = tel.groupby('Segment', observed=True)['Speed'].mean()

# Create figure
fig = plt.figure(figsize=(14, 12))
fig.suptitle(f'Qualifying Lap Analysis — George Russell\nAustrian GP 2026 | Pole Position: {lap_time}',
             fontsize=14, fontweight='bold')

# --- Plot 1: Speed trace with sector shading ---
ax1 = fig.add_subplot(3, 1, 1)
ax1.plot(tel['Distance'], tel['Speed'], color='#00D2BE', linewidth=2)

s1_end = tel[tel['SessionTime'] <= lap['LapStartTime'] + s1]['Distance'].max()
s2_end = tel[tel['SessionTime'] <= lap['LapStartTime'] + s1 + s2]['Distance'].max()

ax1.axvspan(0, s1_end, alpha=0.1, color='#FF3333', label=f'S1: {s1}')
ax1.axvspan(s1_end, s2_end, alpha=0.1, color='#FFF200', label=f'S2: {s2}')
ax1.axvspan(s2_end, tel['Distance'].max(), alpha=0.1, color='#00AA44', label=f'S3: {s3}')

ax1.set_ylabel('Speed (km/h)', fontsize=10)
ax1.set_title('Speed Trace with Sector Breakdown', fontsize=11)
ax1.legend(loc='lower right', fontsize=9)
ax1.grid(True, alpha=0.3)

# --- Plot 2: Throttle and brake ---
ax2 = fig.add_subplot(3, 1, 2)
ax2.plot(tel['Distance'], tel['Throttle'], color='#00AA44',
         linewidth=1.5, label='Throttle %', alpha=0.9)
ax2.plot(tel['Distance'], tel['Brake'].astype(int) * 100,
         color='#FF3333', linewidth=1.5, label='Brake %', alpha=0.9)
ax2.fill_between(tel['Distance'], tel['Throttle'], alpha=0.2, color='#00AA44')
ax2.fill_between(tel['Distance'], tel['Brake'].astype(int) * 100, alpha=0.2, color='#FF3333')
ax2.set_ylabel('Percentage (%)', fontsize=10)
ax2.set_title('Throttle & Brake Application', fontsize=11)
ax2.legend(loc='upper right', fontsize=9)
ax2.grid(True, alpha=0.3)

# --- Plot 3: Mini sector heatmap ---
ax3 = fig.add_subplot(3, 1, 3)
colors_list = plt.cm.RdYlGn(
    (segment_speeds - segment_speeds.min()) /
    (segment_speeds.max() - segment_speeds.min())
)
ax3.bar(range(num_segments), segment_speeds.values,
        color=colors_list, edgecolor='none', width=0.8)
ax3.set_ylabel('Average Speed (km/h)', fontsize=10)
ax3.set_xlabel('Track Segment (start → finish)', fontsize=10)
ax3.set_title('Mini Sector Speed Analysis (Green = Fastest, Red = Slowest)', fontsize=11)
ax3.grid(True, alpha=0.3, axis='y')

s1_seg = int(s1_end / tel['Distance'].max() * num_segments)
s2_seg = int(s2_end / tel['Distance'].max() * num_segments)
ax3.axvline(x=s1_seg, color='white', linestyle='--', linewidth=1.5, label='S1/S2 boundary')
ax3.axvline(x=s2_seg, color='white', linestyle='--', linewidth=1.5, label='S2/S3 boundary')
ax3.legend(fontsize=9)

plt.tight_layout()
plt.savefig('qualifying_analyser.png', dpi=150, bbox_inches='tight')
plt.show()

print(f"\nPole Position Lap: {lap_time}")
print(f"Sector 1: {s1}")
print(f"Sector 2: {s2}")
print(f"Sector 3: {s3}")
print(f"Top Speed: {tel['Speed'].max():.1f} km/h")
print(f"Min Speed: {tel['Speed'].min():.1f} km/h")
