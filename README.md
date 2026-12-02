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

### Test 1: Basic example
 
**Frames:** `3`  
**Reference string:** `7 0 1 2 0 3 0 4 2 3 0 3 2` (13 references)
 
**Comparison**
 
| Algorithm | Faults | Hits | Hit ratio | Fault ratio |
|-----------|--------|------|-----------|-------------|
| FIFO      | 10     | 3    | 23.08%    | 76.92%      |
| LRU       | 9      | 4    | 30.77%    | 69.23%      |
| Optimal   | 7      | 6    | 46.15%    | 53.85%      |
 
**Observation:** The smarter the replacement rule, the fewer the page faults. Optimal is the best, followed by LRU, then FIFO.
 
**Step-by-step output**
 
#### FIFO
 
```text
FIFO PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     7       [7]              FAULT
2     0       [7, 0]           FAULT
3     1       [7, 0, 1]        FAULT
4     2       [2, 0, 1]        FAULT
5     0       [2, 0, 1]        HIT
6     3       [2, 3, 1]        FAULT
7     0       [2, 3, 0]        FAULT
8     4       [4, 3, 0]        FAULT
9     2       [4, 2, 0]        FAULT
10    3       [4, 2, 3]        FAULT
11    0       [0, 2, 3]        FAULT
12    3       [0, 2, 3]        HIT
13    2       [0, 2, 3]        HIT
 
Total page references: 13
Page hits: 3
Page faults: 10
Hit ratio: 23.08%
Fault ratio: 76.92%
```
 
#### LRU
 
```text
LRU PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     7       [7]              FAULT
2     0       [7, 0]           FAULT
3     1       [7, 0, 1]        FAULT
4     2       [2, 0, 1]        FAULT
5     0       [2, 0, 1]        HIT
6     3       [2, 0, 3]        FAULT
7     0       [2, 0, 3]        HIT
8     4       [4, 0, 3]        FAULT
9     2       [4, 0, 2]        FAULT
10    3       [4, 3, 2]        FAULT
11    0       [0, 3, 2]        FAULT
12    3       [0, 3, 2]        HIT
13    2       [0, 3, 2]        HIT
 
Total page references: 13
Page hits: 4
Page faults: 9
Hit ratio: 30.77%
Fault ratio: 69.23%
```
 
#### Optimal
 
```text
OPTIMAL PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     7       [7]              FAULT
2     0       [7, 0]           FAULT
3     1       [7, 0, 1]        FAULT
4     2       [2, 0, 1]        FAULT
5     0       [2, 0, 1]        HIT
6     3       [2, 0, 3]        FAULT
7     0       [2, 0, 3]        HIT
8     4       [2, 4, 3]        FAULT
9     2       [2, 4, 3]        HIT
10    3       [2, 4, 3]        HIT
11    0       [2, 0, 3]        FAULT
12    3       [2, 0, 3]        HIT
13    2       [2, 0, 3]        HIT
 
Total page references: 13
Page hits: 6
Page faults: 7
Hit ratio: 46.15%
Fault ratio: 53.85%
```
 
### Test 2: Belady's anomaly
 
**Reference string:** `1 2 3 4 1 2 5 1 2 3 4 5` (12 references)  
Run it twice per algorithm: once with `3` frames and once with `4` frames.
 
**Comparison**
 
| Algorithm | Faults (3 frames) | Faults (4 frames) | Result of adding a frame |
|-----------|-------------------|-------------------|--------------------------|
| FIFO      | 9                 | **10**            | Worse (Belady's anomaly) |
| LRU       | 10                | 8                 | Better                   |
| Optimal   | 7                 | 6                 | Better                   |
 
**Observation:** With FIFO, giving the system more frames *increased* the number of faults. LRU and Optimal never behave this way. Note also that with 3 frames, LRU (10 faults) is worse than FIFO (9 faults) on this particular input, so LRU is usually better than FIFO but not guaranteed to be on every input. Optimal is always the best.
 
**Step-by-step output with 3 frames**
 
#### FIFO
 
```text
FIFO PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     1       [1]              FAULT
2     2       [1, 2]           FAULT
3     3       [1, 2, 3]        FAULT
4     4       [4, 2, 3]        FAULT
5     1       [4, 1, 3]        FAULT
6     2       [4, 1, 2]        FAULT
7     5       [5, 1, 2]        FAULT
8     1       [5, 1, 2]        HIT
9     2       [5, 1, 2]        HIT
10    3       [5, 3, 2]        FAULT
11    4       [5, 3, 4]        FAULT
12    5       [5, 3, 4]        HIT
 
Total page references: 12
Page hits: 3
Page faults: 9
Hit ratio: 25.00%
Fault ratio: 75.00%
```
 
#### LRU
 
```text
LRU PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     1       [1]              FAULT
2     2       [1, 2]           FAULT
3     3       [1, 2, 3]        FAULT
4     4       [4, 2, 3]        FAULT
5     1       [4, 1, 3]        FAULT
6     2       [4, 1, 2]        FAULT
7     5       [5, 1, 2]        FAULT
8     1       [5, 1, 2]        HIT
9     2       [5, 1, 2]        HIT
10    3       [3, 1, 2]        FAULT
11    4       [3, 4, 2]        FAULT
12    5       [3, 4, 5]        FAULT
 
Total page references: 12
Page hits: 2
Page faults: 10
Hit ratio: 16.67%
Fault ratio: 83.33%
```
 
#### Optimal
 
```text
OPTIMAL PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     1       [1]              FAULT
2     2       [1, 2]           FAULT
3     3       [1, 2, 3]        FAULT
4     4       [1, 2, 4]        FAULT
5     1       [1, 2, 4]        HIT
6     2       [1, 2, 4]        HIT
7     5       [1, 2, 5]        FAULT
8     1       [1, 2, 5]        HIT
9     2       [1, 2, 5]        HIT
10    3       [3, 2, 5]        FAULT
11    4       [4, 2, 5]        FAULT
12    5       [4, 2, 5]        HIT
 
Total page references: 12
Page hits: 5
Page faults: 7
Hit ratio: 41.67%
Fault ratio: 58.33%
```
 
**Step-by-step output with 4 frames**
 
#### FIFO
 
```text
FIFO PAGE REPLACEMENT
Step  Page    Frames                Result
--------------------------------------------
1     1       [1]                   FAULT
2     2       [1, 2]                FAULT
3     3       [1, 2, 3]             FAULT
4     4       [1, 2, 3, 4]          FAULT
5     1       [1, 2, 3, 4]          HIT
6     2       [1, 2, 3, 4]          HIT
7     5       [5, 2, 3, 4]          FAULT
8     1       [5, 1, 3, 4]          FAULT
9     2       [5, 1, 2, 4]          FAULT
10    3       [5, 1, 2, 3]          FAULT
11    4       [4, 1, 2, 3]          FAULT
12    5       [4, 5, 2, 3]          FAULT
 
Total page references: 12
Page hits: 2
Page faults: 10
Hit ratio: 16.67%
Fault ratio: 83.33%
```
 
#### LRU
 
```text
LRU PAGE REPLACEMENT
Step  Page    Frames                Result
--------------------------------------------
1     1       [1]                   FAULT
2     2       [1, 2]                FAULT
3     3       [1, 2, 3]             FAULT
4     4       [1, 2, 3, 4]          FAULT
5     1       [1, 2, 3, 4]          HIT
6     2       [1, 2, 3, 4]          HIT
7     5       [1, 2, 5, 4]          FAULT
8     1       [1, 2, 5, 4]          HIT
9     2       [1, 2, 5, 4]          HIT
10    3       [1, 2, 5, 3]          FAULT
11    4       [1, 2, 4, 3]          FAULT
12    5       [5, 2, 4, 3]          FAULT
 
Total page references: 12
Page hits: 4
Page faults: 8
Hit ratio: 33.33%
Fault ratio: 66.67%
```
 
#### Optimal
 
```text
OPTIMAL PAGE REPLACEMENT
Step  Page    Frames                Result
--------------------------------------------
1     1       [1]                   FAULT
2     2       [1, 2]                FAULT
3     3       [1, 2, 3]             FAULT
4     4       [1, 2, 3, 4]          FAULT
5     1       [1, 2, 3, 4]          HIT
6     2       [1, 2, 3, 4]          HIT
7     5       [1, 2, 3, 5]          FAULT
8     1       [1, 2, 3, 5]          HIT
9     2       [1, 2, 3, 5]          HIT
10    3       [1, 2, 3, 5]          HIT
11    4       [4, 2, 3, 5]          FAULT
12    5       [4, 2, 3, 5]          HIT
 
Total page references: 12
Page hits: 6
Page faults: 6
Hit ratio: 50.00%
Fault ratio: 50.00%
```
 
### Test 3: Longer reference string
 
**Frames:** `3`  
**Reference string:** `7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1` (20 references)
 
**Comparison**
 
| Algorithm | Faults | Hits | Hit ratio | Fault ratio |
|-----------|--------|------|-----------|-------------|
| FIFO      | 15     | 5    | 25.00%    | 75.00%      |
| LRU       | 12     | 8    | 40.00%    | 60.00%      |
| Optimal   | 9      | 11   | 55.00%    | 45.00%      |
 
**Observation:** On a longer input, the gap between the algorithms grows. Optimal needs 9 faults compared with FIFO's 15.
 
**Step-by-step output**
 
#### FIFO
 
```text
FIFO PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     7       [7]              FAULT
2     0       [7, 0]           FAULT
3     1       [7, 0, 1]        FAULT
4     2       [2, 0, 1]        FAULT
5     0       [2, 0, 1]        HIT
6     3       [2, 3, 1]        FAULT
7     0       [2, 3, 0]        FAULT
8     4       [4, 3, 0]        FAULT
9     2       [4, 2, 0]        FAULT
10    3       [4, 2, 3]        FAULT
11    0       [0, 2, 3]        FAULT
12    3       [0, 2, 3]        HIT
13    2       [0, 2, 3]        HIT
14    1       [0, 1, 3]        FAULT
15    2       [0, 1, 2]        FAULT
16    0       [0, 1, 2]        HIT
17    1       [0, 1, 2]        HIT
18    7       [7, 1, 2]        FAULT
19    0       [7, 0, 2]        FAULT
20    1       [7, 0, 1]        FAULT
 
Total page references: 20
Page hits: 5
Page faults: 15
Hit ratio: 25.00%
Fault ratio: 75.00%
```
 
#### LRU
 
```text
LRU PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     7       [7]              FAULT
2     0       [7, 0]           FAULT
3     1       [7, 0, 1]        FAULT
4     2       [2, 0, 1]        FAULT
5     0       [2, 0, 1]        HIT
6     3       [2, 0, 3]        FAULT
7     0       [2, 0, 3]        HIT
8     4       [4, 0, 3]        FAULT
9     2       [4, 0, 2]        FAULT
10    3       [4, 3, 2]        FAULT
11    0       [0, 3, 2]        FAULT
12    3       [0, 3, 2]        HIT
13    2       [0, 3, 2]        HIT
14    1       [1, 3, 2]        FAULT
15    2       [1, 3, 2]        HIT
16    0       [1, 0, 2]        FAULT
17    1       [1, 0, 2]        HIT
18    7       [1, 0, 7]        FAULT
19    0       [1, 0, 7]        HIT
20    1       [1, 0, 7]        HIT
 
Total page references: 20
Page hits: 8
Page faults: 12
Hit ratio: 40.00%
Fault ratio: 60.00%
```
 
#### Optimal
 
```text
OPTIMAL PAGE REPLACEMENT
Step  Page    Frames           Result
---------------------------------------
1     7       [7]              FAULT
2     0       [7, 0]           FAULT
3     1       [7, 0, 1]        FAULT
4     2       [2, 0, 1]        FAULT
5     0       [2, 0, 1]        HIT
6     3       [2, 0, 3]        FAULT
7     0       [2, 0, 3]        HIT
8     4       [2, 4, 3]        FAULT
9     2       [2, 4, 3]        HIT
10    3       [2, 4, 3]        HIT
11    0       [2, 0, 3]        FAULT
12    3       [2, 0, 3]        HIT
13    2       [2, 0, 3]        HIT
14    1       [2, 0, 1]        FAULT
15    2       [2, 0, 1]        HIT
16    0       [2, 0, 1]        HIT
17    1       [2, 0, 1]        HIT
18    7       [7, 0, 1]        FAULT
19    0       [7, 0, 1]        HIT
20    1       [7, 0, 1]        HIT
 
Total page references: 20
Page hits: 11
Page faults: 9
Hit ratio: 55.00%
Fault ratio: 45.00%
```
 
### Summary of results
 
| Test | Frames | References | FIFO faults | LRU faults | Optimal faults |
|------|--------|------------|-------------|------------|----------------|
| 1    | 3      | 13         | 10          | 9          | 7              |
| 2a   | 3      | 12         | 9           | 10         | 7              |
| 2b   | 4      | 12         | 10          | 8          | 6              |
| 3    | 3      | 20         | 15          | 12         | 9              |
 
In every test, Optimal has the fewest faults. It is the theoretical benchmark: it needs knowledge of future references, so a real operating system cannot use it.
