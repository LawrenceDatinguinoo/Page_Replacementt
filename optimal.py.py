"""
Optimal Page Replacement Simulator
Console-based implementation with input validation and a readable step table.
"""


def read_positive_int(prompt):
    """Read an integer greater than zero."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value > 0:
                return value
            print("  [!] Please enter a number greater than zero.")
        except ValueError:
            print("  [!] Invalid input. Enter a whole number.")


def read_page_references():
    """Read page numbers separated by spaces or commas."""
    while True:
        raw = input("  Page reference string: ").replace(",", " ").strip()
        try:
            pages = [int(item) for item in raw.split()]
            if pages:
                return pages
            print("  [!] Enter at least one page number.")
        except ValueError:
            print("  [!] Use whole numbers separated by spaces or commas.")


def simulate_optimal(pages, frame_count):
    """
    Run Optimal Page Replacement.

    When a fault occurs and all frames are full, replace the page whose
    next use is farthest in the future. A page never used again is
    considered to have an infinite next-use distance.
    """
    frames = []
    hits = 0
    faults = 0
    history = []

    for index, page in enumerate(pages):
        if page in frames:
            outcome = "HIT"
            hits += 1
            replaced = "-"
        else:
            outcome = "FAULT"
            faults += 1
            replaced = "-"

            if len(frames) < frame_count:
                frames.append(page)
            else:
                future_pages = pages[index + 1:]
                next_use = {
                    current: (
                        future_pages.index(current)
                        if current in future_pages
                        else float("inf")
                    )
                    for current in frames
                }
                victim = max(frames, key=lambda current: next_use[current])
                replaced = str(victim)
                frames[frames.index(victim)] = page

        history.append({
            "step": index + 1,
            "page": page,
            "frames": frames.copy(),
            "result": outcome,
            "replaced": replaced,
        })

    return history, hits, faults


def print_header():
    print("\n" + "=" * 66)
    print("             OPTIMAL PAGE REPLACEMENT SIMULATOR")
    print("=" * 66)
    print("  Operating Systems | Page Replacement Algorithm")
    print("-" * 66)


def print_results(history, hits, faults, frame_count):
    total = len(history)
    frame_width = max(8, frame_count * 7)

    print("\n" + "=" * 66)
    print("                         SIMULATION")
    print("=" * 66)
    print(
        f"{'STEP':<7}{'PAGE':<8}"
        f"{'FRAME CONTENTS':<{frame_width}}{'RESULT':<10}{'REPLACED'}"
    )
    print("-" * (35 + frame_width))

    for row in history:
        frame_text = "[" + ", ".join(map(str, row["frames"])) + "]"
        print(
            f"{row['step']:<7}{row['page']:<8}"
            f"{frame_text:<{frame_width}}"
            f"{row['result']:<10}{row['replaced']}"
        )

    hit_ratio = hits / total
    fault_ratio = faults / total

    print("\n" + "=" * 66)
    print("                       SUMMARY")
    print("=" * 66)
    print(f"  Total page references : {total}")
    print(f"  Number of frames      : {frame_count}")
    print(f"  Page hits             : {hits}")
    print(f"  Page faults           : {faults}")
    print(f"  Hit ratio             : {hit_ratio:.2%}")
    print(f"  Fault ratio           : {fault_ratio:.2%}")
    print("=" * 66)


def main():
    print_header()
    frame_count = read_positive_int("  Number of frames: ")
    pages = read_page_references()

    print("\n  Running Optimal Page Replacement...")
    history, hits, faults = simulate_optimal(pages, frame_count)
    print_results(history, hits, faults, frame_count)
    print("\n  Simulation completed.\n")


if __name__ == "__main__":
    main()
