# Simulasi Seleksi Jalur Pemeriksaan Barang Impor (Bea Cukai)

A discrete simulation of the Indonesian customs (**Bea Cukai**) inspection-lane assignment process, comparing five algorithms on the same synthetic workload.

## Simulation rules

Each imported item gets a random risk score (1–100). The lane is assigned by threshold:

| Risk score | Lane |
|---|---|
| > 75 | Merah (red — full inspection) |
| 40 – 75 | Kuning (yellow — document check) |
| < 40 | Hijau (green — release) |

Items are processed in different orders by each algorithm; the simulation measures how long each strategy takes to assign lanes to all items.

## Algorithms compared

- **Brute force** — repeatedly scan for the highest risk (O(n²))
- **Greedy** — sort by risk, then assign (O(n log n))
- **BFS** — breadth-first traversal over a queue
- **DFS** — depth-first traversal over a stack
- **Priority queue** — heap-based selection

## Usage

```bash
python simulasiBeaCukai.py
```

The script benchmarks three dataset sizes (1,000 / 10,000 / 100,000 items) and prints elapsed time per algorithm. Brute force is skipped for 100k items because it is intentionally too slow.

## Why this project

An academic exercise in comparing algorithmic strategies (sorting vs. search vs. traversal) on a realistic customs workflow, including the trade-offs between simplicity and scalability.

## Tech

Python 3 · standard library only (`time`, `random`, `heapq`, `collections.deque`)
