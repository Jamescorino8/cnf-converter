"""Remove ε-productions."""
from __future__ import annotations

from itertools import product

from cnf.grammar import Grammar


def find_nullable(G: Grammar) -> set[str]:
    """Return variables that derive ε."""
    nullable = set()
    changed = True
    while changed:
        changed = False
        for A, rules in G.R.items():
            if A in nullable:
                continue
            for rhs in rules:
                # An empty rhs / ε passes automatically
                if all(sym in nullable for sym in rhs):
                    nullable.add(A)
                    changed = True
                    break
    return nullable


def remove_epsilon(G: Grammar) -> tuple[Grammar, set[str], bool]:
    """Remove ε-rules. Returns (grammar, nullable, ε in language)."""
    G = G.copy()
    nullable = find_nullable(G)
    eps_in_lang = G.S in nullable

    # Expand: for every rule, add each version with nullable symbols kept or dropped.
    new_R = {}
    for A, rules in G.R.items():
        new_R[A] = set()
        for rhs in rules:
            positions = [i for i, sym in enumerate(rhs) if sym in nullable]
            for choice in product([True, False], repeat=len(positions)):
                keep = dict(zip(positions, choice))
                new_rhs = tuple(sym for i, sym in enumerate(rhs) if keep.get(i, True))
                new_R[A].add(new_rhs)

    # Clean up. Drop ε rules and self-loops A -> A.
    for A in new_R:
        if not (A == G.S and eps_in_lang):
            new_R[A].discard(())
        new_R[A].discard((A,))

    # Remove variables left with no rules, and any rule that mentions them.
    dead = {A for A, rules in new_R.items() if not rules}
    for A in dead:
        del new_R[A]
        G.V.discard(A)
    for A in new_R:
        new_R[A] = {rhs for rhs in new_R[A] if not any(sym in dead for sym in rhs)}

    G.R = new_R
    return G, nullable, eps_in_lang
