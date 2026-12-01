"""Step 6: check that a grammar is in Chomsky Normal Form."""
from __future__ import annotations

from cnf.grammar import Grammar


def is_cnf(G: Grammar, eps_in_lang: bool) -> list[str]:
    """Return a list of rules that break CNF (empty list means G is in CNF).

    Allowed forms:
      A -> B C   (B, C variables, neither is the start variable)
      A -> a     (a terminal)
      S -> ε     (start variable only, and only if ε is in the language)
    """
    errors = []
    for A, rules in G.R.items():
        for rhs in rules:
            rule = f"{A} → {G.format_rhs(rhs)}"
            if len(rhs) == 2:
                if not all(G.is_variable(s) for s in rhs):
                    errors.append(f"{rule}: both symbols must be variables")
                elif G.S in rhs:
                    errors.append(f"{rule}: start variable may not appear on a right-hand side")
            elif len(rhs) == 1:
                if not G.is_terminal(rhs[0]):
                    errors.append(f"{rule}: single symbol must be a terminal")
            elif len(rhs) == 0:
                if not (A == G.S and eps_in_lang):
                    errors.append(f"{rule}: ε allowed only for the start variable when ε ∈ L")
            else:
                errors.append(f"{rule}: right-hand side longer than 2")
    return errors
