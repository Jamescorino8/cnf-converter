"""Break long rules into binary rules."""
from __future__ import annotations

from cnf.grammar import Grammar


def binarize(G: Grammar) -> tuple[Grammar, dict[tuple[str, ...], str]]:
    """Split rules of length ≥ 3 into chains of two-variable rules. Returns (grammar, mapping)."""
    G = G.copy()
    tail_var = {}
    counter = 1
    new_R = {A: set() for A in G.R}

    def fresh_name() -> str:
        nonlocal counter
        while f"C{counter}" in G.V:
            counter += 1
        name = f"C{counter}"
        counter += 1
        G.V.add(name)
        return name

    def get_var(tail: tuple[str, ...]) -> str:
        if tail in tail_var:
            return tail_var[tail]
        C = fresh_name()
        tail_var[tail] = C
        if len(tail) == 2:
            new_R[C] = {tail}
        else:
            new_R[C] = {(tail[0], get_var(tail[1:]))}
        return C

    for A, rules in G.R.items():
        for rhs in rules:
            if len(rhs) <= 2:
                new_R[A].add(rhs)
            else:
                new_R[A].add((rhs[0], get_var(rhs[1:])))

    G.R = new_R
    return G, tail_var
