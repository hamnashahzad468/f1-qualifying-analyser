# F1 Qualifying Lap Analyser

A Python tool that performs a detailed breakdown of a Formula 1 pole position 
qualifying lap, visualising speed, throttle, braking, and mini sector performance 
using real telemetry data from the FastF1 API.

## What it does

This script pulls the fastest qualifying lap telemetry for a chosen driver and 
produces three stacked charts:

- Speed trace with sector shading — shows exactly which sector each part of 
  the lap belongs to, with S1/S2/S3 times in the legend
- Throttle and brake application — full lap driver inputs showing braking zones 
  and throttle pick-up points
- Mini sector speed heatmap — 25 track segments coloured green (fastest) to 
  red (slowest), showing exactly which parts of the circuit are high or low speed

## Example Output

![Qualifying Lap Analysis](qualifying_analyser.png)

This example analyses George Russell's pole position lap at the 2026 Austrian GP 
(1:06.113). The analysis shows Russell was on full throttle for the majority of 
the lap, with three distinct heavy braking zones visible. The mini sector heatmap 
clearly reveals the stop-go nature of the Red Bull Ring circuit.

## Tech Stack

- Python
- [FastF1](https://github.com/theOehrly/Fast-F1) — official F1 timing and telemetry data
- Matplotlib — data visualisation
- Pandas — data handling and segmentation
- NumPy — numerical calculations

## How to Run

1. Install dependencies: `pip install fastf1 matplotlib pandas numpy`
2. Run the script: `python qualifying_analyser.py`
3. Chart will display and save as `qualifying_analyser.png`

## Why This Project

Qualifying lap analysis is one of the most detailed tools used by F1 performance 
engineers to understand where lap time is being gained or lost. Breaking a lap 
into mini sectors reveals circuit-specific performance characteristics that inform 
car setup decisions for the race.

## Author

Hamna Shahzad — BS Electrical Engineering, International Islamic University Islamabad
