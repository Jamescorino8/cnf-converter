from cnf.epsilon import remove_epsilon
from cnf.start import add_new_start
from grammars import class_example


def main():
    G = class_example()
    G.print_grammar("Step 1: Original grammar")

    G = add_new_start(G)
    G.print_grammar("Pre-step: Add new start variable")

    G, nullable, eps_in_lang = remove_epsilon(G)
    G.print_grammar("Step 2: Remove ε-productions")
    print(f"Nullable variables: {{{', '.join(sorted(nullable))}}}")
    print(f"ε in language: {eps_in_lang}")


if __name__ == "__main__":
    main()
