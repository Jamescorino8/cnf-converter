from cnf.start import add_new_start
from grammars import class_example


def main():
    G = class_example()
    G.print_grammar("Step 1: Original grammar")

    G = add_new_start(G)
    G.print_grammar("Pre-step: Add new start variable")


if __name__ == "__main__":
    main()
