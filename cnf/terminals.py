"""Replace terminals in long rules."""
from __future__ import annotations

from cnf.grammar import Grammar


def replace_terminals(G: Grammar) -> tuple[Grammar, dict[str, str]]:
    """Replace terminals in rules of length ≥ 2 with T_a → a. Returns (grammar, mapping)."""
    G = G.copy()
    term_var = {}

    def var_for(sym: str) -> str:
        if sym not in term_var:
            name = f"T_{sym}"
            while name in G.V:
                name += "'"
            G.V.add(name)
            term_var[sym] = name
        return term_var[sym]

    new_R = {A: set() for A in G.R}
    for A, rules in G.R.items():
        for rhs in rules:
            if len(rhs) < 2:
                new_R[A].add(rhs)
            else:
                new_R[A].add(tuple(var_for(s) if G.is_terminal(s) else s for s in rhs))

    for sym, name in term_var.items():
        new_R[name] = {(sym,)}

    G.R = new_R
    return G, term_var
