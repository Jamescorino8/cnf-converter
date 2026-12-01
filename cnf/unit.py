"""Remove unit productions."""
from __future__ import annotations

from cnf.grammar import Grammar


def is_unit(G: Grammar, rhs: tuple[str, ...]) -> bool:
    return len(rhs) == 1 and G.is_variable(rhs[0])


def find_unit_pairs(G: Grammar) -> set[tuple[str, str]]:
    """Return pairs (A, B) where A derives B by unit rules."""
    pairs = {(A, A) for A in G.V}
    changed = True
    while changed:
        changed = False
        for A, B in list(pairs):
            for rhs in G.R.get(B, set()):
                if is_unit(G, rhs) and (A, rhs[0]) not in pairs:
                    pairs.add((A, rhs[0]))
                    changed = True
    return pairs


def remove_unit(G: Grammar) -> tuple[Grammar, set[tuple[str, str]]]:
    """Remove unit rules. Returns (grammar, unit pairs)."""
    G = G.copy()
    pairs = find_unit_pairs(G)

    new_R = {A: set() for A in G.V}
    for A, B in pairs:
        for rhs in G.R.get(B, set()):
            if not is_unit(G, rhs):
                new_R[A].add(rhs)

    G.R = new_R
    return G, pairs
