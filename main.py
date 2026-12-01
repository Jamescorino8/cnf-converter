"""Convert a CFG to CNF, printing each step."""
from cnf.binarize import binarize
from cnf.epsilon import remove_epsilon
from cnf.start import add_new_start
from cnf.terminals import replace_terminals
from cnf.unit import remove_unit
from cnf.validate import is_cnf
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

    G, unit_pairs = remove_unit(G)
    G.print_grammar("Step 3: Remove unit productions")
    nontrivial = sorted(f"({A}, {B})" for A, B in unit_pairs if A != B)
    print(f"Unit pairs used: {', '.join(nontrivial) if nontrivial else 'none'}")

    G, term_var = replace_terminals(G)
    G.print_grammar("Step 4: Replace terminals in long productions")
    new_vars = ", ".join(f"{v} → {t}" for t, v in sorted(term_var.items()))
    print(f"New terminal variables: {new_vars if new_vars else 'none'}")

    G, tail_var = binarize(G)
    G.print_grammar("Step 5: Break long productions into two variables")
    chains = ", ".join(f"{v} → {' '.join(t)}" for t, v in sorted(tail_var.items(), key=lambda x: x[1]))
    print(f"New chain variables: {chains if chains else 'none'}")

    G.print_grammar("Step 6: Final grammar in Chomsky Normal Form")
    errors = is_cnf(G, eps_in_lang)
    if errors:
        print("\nNOT in CNF:")
        for e in errors:
            print("  " + e)
    else:
        print("\nGrammar is in CNF ✓")


if __name__ == "__main__":
    main()
