"""Grammar G = (V, Σ, R, S)."""
from __future__ import annotations

import copy


class Grammar:
    """CFG with V, Sigma, R (variable -> set of tuples, () = ε) and start S."""

    def __init__(self, variables, terminals, rules, start):
        self.V = variables
        self.Sigma = terminals
        self.R = rules
        self.S = start

    def is_variable(self, sym) -> bool:
        return sym in self.V

    def is_terminal(self, sym) -> bool:
        return sym in self.Sigma

    def copy(self) -> Grammar:
        """Return a deep copy."""
        return copy.deepcopy(self)

    def format_rhs(self, rhs) -> str:
        """Format a right-hand side; () prints as ε."""
        if rhs == ():
            return "ε"
        return " ".join(rhs)

    def print_grammar(self, title) -> None:
        """Print V, Σ, S and R under a title."""
        print()
        print(f"=== {title} ===")
        print(f"V = {{{', '.join(sorted(self.V))}}}")
        print(f"Σ = {{{', '.join(sorted(self.Sigma))}}}")
        print(f"S = {self.S}")
        print("R:")

        order = [self.S] + sorted(A for A in self.R if A != self.S)
        for A in order:
            if not self.R.get(A):
                continue
            alts = " | ".join(self.format_rhs(rhs) for rhs in sorted(self.R[A]))
            print(f"  {A} → {alts}")
