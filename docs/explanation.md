# CFG to Chomsky Normal Form Converter

**ICSI 409 Individual | James Corino**

## Overview

This program converts a context-free grammar into an equivalent grammar in Chomsky Normal Form (CNF) and prints the
grammar after every transformation. No grammar was assigned in the handout, so the program uses the in-class grammar:

S → aSb | bY | Ya  
Y → bY | aY | ε

## Representation

A grammar is stored as G = (V, Σ, R, S) in a `Grammar` class. V and Σ are sets of strings, S is the start variable, and
R is a dictionary that maps each variable to a set of right-hand sides. Each right-hand side is a tuple of symbols, so
multi-character variables like `T_a` work, and the empty tuple `()` represents ε. Using sets removes duplicate rules
automatically. Each step takes a grammar, returns a new copy, and lives in its own module.

## Conversion Steps

**New start variable.** If the start symbol appears on a right-hand side, the program adds S0 → S and makes S0 the
start. This guarantees the start variable never appears on a right-hand side, so it can keep S0 → ε if needed.

**Remove ε-productions.** The program first finds all nullable variables by repeating passes until no new variable can
derive ε. For each rule, it then adds every version with nullable symbols kept or dropped (for example, aSb also gives
ab when S is nullable). Finally it deletes all ε-rules, except S0 → ε when ε is in the language, and removes self-loops
like A → A. For this grammar, Y is nullable.

**Remove unit productions.** The program computes all unit pairs (A, B), meaning A can reach B using only unit rules, by
repeating passes until no new pair appears. This handles cycles such as A → B, B → A. Each variable A then receives
every non-unit rule of each B it can reach. Here, S0 → S is replaced by all of S's rules.

**Replace terminals in long productions.** In every rule of length two or more, each terminal a is replaced by a new
variable T_a, and the rule T_a → a is added once. Single-terminal rules like A → a are already valid and are left
unchanged.

**Break long productions.** Any rule A → X1 X2 … Xk with k ≥ 3 is split into a chain A → X1 C1, C1 → X2 C2, …, ending
with two symbols. Identical tails share one variable, so S0 → T_a S T_b and S → T_a S T_b both use C1 → S T_b.

## Verification

After the last step, `is_cnf` checks every rule against the three allowed forms: A → BC (two variables, neither the
start), A → a (one terminal), and S → ε (start variable only, when ε is in the language). It lists any rule that breaks
these forms. The final grammar passes, and it also matches the solution worked by hand in class.
