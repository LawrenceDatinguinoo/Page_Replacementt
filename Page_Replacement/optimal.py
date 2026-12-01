"""Optimal page replacement simulator — console version."""


def read_input():
    while True:
        try:
            frame_count = int(input("Enter number of frames: ").strip())
            if frame_count > 0:
                break
            print("Frame count must be greater than zero.")
        except ValueError:
            print("Please enter a whole number.")

    while True:
        raw = input("Enter page reference string (e.g. 7 0 1 2 0 3): ").replace(",", " ")
        try:
            pages = [int(value) for value in raw.split()]
            if pages:
                return frame_count, pages
            print("Please enter at least one page number.")
        except ValueError:
            print("Use whole numbers separated by spaces or commas.")


def simulate(pages, frame_count):
    frames = []
    hits = faults = 0
    rows = []

    for index, page in enumerate(pages):
        if page in frames:
            outcome = "HIT"
            hits += 1
        else:
            outcome = "FAULT"
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            else:
                # Replace the page whose next use is farthest away; a page
                # that is never used again has an infinite next-use distance.
                future = pages[index + 1:]
                next_uses = {
                    frame: future.index(frame) if frame in future else float("inf")
                    for frame in frames
                }
                victim = max(frames, key=lambda frame: next_uses[frame])
                frames[frames.index(victim)] = page
        rows.append((page, frames.copy(), outcome))
    return rows, hits, faults


def main():
    frame_count, pages = read_input()
    rows, hits, faults = simulate(pages, frame_count)
    print("\nOPTIMAL PAGE REPLACEMENT")
    print(f"{'Step':<6}{'Page':<8}{'Frames':<{frame_count * 5 + 2}}Result")
    print("-" * (frame_count * 5 + 24))
    for step, (page, frames, outcome) in enumerate(rows, start=1):
        frame_view = "[" + ", ".join(str(x) for x in frames) + "]"
        print(f"{step:<6}{page:<8}{frame_view:<{frame_count * 5 + 2}}{outcome}")
    total = len(pages)
    print(f"\nTotal page references: {total}")
    print(f"Page hits: {hits}")
    print(f"Page faults: {faults}")
    print(f"Hit ratio: {hits / total:.2%}")
    print(f"Fault ratio: {faults / total:.2%}")


if __name__ == "__main__":
    main()
