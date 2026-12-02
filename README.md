# Page Replacement Algorithms (Console Project)

A console-only Python project with three page replacement algorithms:

- `fifo.py` — First-In, First-Out
- `lru.py` — Least Recently Used
- `optimal.py` — Optimal (replaces the page whose next use is farthest in the future)
- `main.py` — console menu to choose an algorithm
- `console_ui.py` — menu display and input helper

## Requirements

Python 3.8 or newer. No third-party packages are needed.

## Run the menu

Open a terminal in this folder and run:

```bash
python main.py
```

Choose FIFO, LRU, or Optimal from the menu. You can also run each algorithm directly:

```bash
python fifo.py
python lru.py
python optimal.py
```

On some systems, use `python3` instead of `python`.

Each algorithm asks for the number of frames, then a page reference string. Separate page numbers with spaces or commas, for example:

```text
Enter number of frames: 3
Enter page reference string (e.g. 7 0 1 2 0 3): 7 0 1 2 0 3 0 4 2 3 0 3 2
```

The console prints the frame contents after every reference, whether it was a hit or fault, and the total hits, faults, and ratios.

## Test Cases
 
Run each test case on all three algorithms (FIFO, LRU, Optimal) using the same input, then compare the results. The expected values below were verified by running the program.
 
### Test 1: Basic example
 
- **Frames:** `3`
- **Reference string:** `7 0 1 2 0 3 0 4 2 3 0 3 2` (13 references)
| Algorithm | Faults | Hits | Hit ratio | Fault ratio |
|-----------|--------|------|-----------|-------------|
| FIFO      | 10     | 3    | 23.08%    | 76.92%      |
| LRU       | 9      | 4    | 30.77%    | 69.23%      |
| Optimal   | 7      | 6    | 46.15%    | 53.85%      |
 
**Observation:** The smarter the replacement rule, the fewer the page faults. Optimal is the best, followed by LRU, then FIFO.
 
### Test 2: Belady's anomaly
 
- **Reference string:** `1 2 3 4 1 2 5 1 2 3 4 5` (12 references)
- Run it twice per algorithm: once with `3` frames and once with `4` frames.
| Algorithm | Faults (3 frames) | Faults (4 frames) | Result of adding a frame |
|-----------|-------------------|-------------------|--------------------------|
| FIFO      | 9                 | **10**            | Worse (Belady's anomaly) |
| LRU       | 10                | 8                 | Better                   |
| Optimal   | 7                 | 6                 | Better                   |
 
**Observation:** With FIFO, giving the system more frames *increased* the number of faults. LRU and Optimal never behave this way. Note also that with 3 frames, LRU (10 faults) is worse than FIFO (9 faults) on this particular input, so LRU is usually better than FIFO but not guaranteed to be on every input. Optimal is always the best.
 
### Test 3: Longer reference string
 
- **Frames:** `3`
- **Reference string:** `7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1` (20 references)
| Algorithm | Faults | Hits | Hit ratio | Fault ratio |
|-----------|--------|------|-----------|-------------|
| FIFO      | 15     | 5    | 25.00%    | 75.00%      |
| LRU       | 12     | 8    | 40.00%    | 60.00%      |
| Optimal   | 9      | 11   | 55.00%    | 45.00%      |
 
**Observation:** On a longer input, the gap between the algorithms grows. Optimal needs 9 faults compared with FIFO's 15.
 
### Summary of results
 
| Test | Frames | References | FIFO faults | LRU faults | Optimal faults |
|------|--------|------------|-------------|------------|----------------|
| 1    | 3      | 13         | 10          | 9          | 7              |
| 2a   | 3      | 12         | 9           | 10         | 7              |
| 2b   | 4      | 12         | 10          | 8          | 6              |
| 3    | 3      | 20         | 15          | 12         | 9              |
 
In every test, Optimal has the fewest faults. It is the theoretical benchmark: it needs knowledge of future references, so a real operating system cannot use it.
