import console_ui
import fifo
import lru
import optimal


ALGORITHMS = {
    "1": ("FIFO", fifo.main),
    "2": ("LRU", lru.main),
    "3": ("Optimal", optimal.main),
}


def main():
    while True:
        console_ui.show_menu()
        choice = console_ui.read_choice()
        if choice == "0":
            print("Goodbye!")
            break
        name, run_algorithm = ALGORITHMS[choice]
        print(f"\nSelected: {name}")
        run_algorithm()


if __name__ == "__main__":
    main()
