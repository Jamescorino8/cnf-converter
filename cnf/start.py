"""Add a new start variable."""
from __future__ import annotations

from cnf.grammar import Grammar


def add_new_start(G: Grammar) -> Grammar:
    """Add S0 → S if S appears on a right-hand side."""
    G = G.copy()

    appears_on_rhs = any(G.S in rhs for rules in G.R.values() for rhs in rules)
    if not appears_on_rhs:
        return G

    new_start = "S0"
    G.V.add(new_start)
    G.R[new_start] = {(G.S,)}
    G.S = new_start
    return G
