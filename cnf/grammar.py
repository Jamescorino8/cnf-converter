import copy


class Grammar:
    def __init__(self, variables, terminals, rules, start):
        self.V = set[str]
        self.Sigma = set[str]
        self.R = dict[str, set[tuple[str, ...]]]
        self.S = str

    def is_variable(self, sym) -> bool:
        return sym in self.V

    def is_terminal(self, sym) -> bool:
        return sym in self.Sigma

    def copy(self) -> Grammar:
        return copy.deepcopy(self)
