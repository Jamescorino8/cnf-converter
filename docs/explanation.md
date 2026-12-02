# CFG to Chomsky Normal Form Converter

**ICSI 409 Mini-Project | James Corino**

## Overview

This program converts a context-free grammar into an equivalent grammar in Chomsky Normal Form and prints the grammar after every step. No grammar was assigned, so the program uses the grammar from class:

S → aSb | bY | Ya  
Y → bY | aY | ε

## Representation

The grammar is stored as G = (V, Σ, R, S) in a `Grammar` class. V is the set of variables, Σ is the set of terminals, and S is the start variable. R is a dictionary that maps each variable to a set of right-hand sides. Each right-hand side is a tuple of symbols, and an empty tuple stands for ε. Because R uses sets, duplicate rules are removed automatically. Each step is in its own file and returns a new copy of the grammar.

## Conversion Steps

**New start variable.** If the start symbol appears on a right-hand side, the program adds S0 → S and makes S0 the new start. This way the start variable never appears on a right-hand side, so it can keep S0 → ε if the language contains ε.

**Remove ε-productions.** First, the program finds every nullable variable, meaning every variable that can produce ε. It keeps checking the rules until no new nullable variables are found. Next, it rewrites each rule in every way that keeps or drops its nullable symbols. For example, if S is nullable, aSb also produces ab. Last, it deletes the ε-rules and any rule of the form A → A. In this grammar, Y is the only nullable variable.

**Remove unit productions.** A unit production is a rule with a single variable on the right side, such as A → B. The program finds every pair of variables A and B where A can reach B using only unit rules. It keeps checking until no new pairs are found, so cycles like A → B and B → A do not cause problems. Then A gets all of B's rules that are not unit rules. In this grammar, S0 → S is replaced by all of S's rules.

**Replace terminals in long productions.** In every rule with two or more symbols, each terminal a is replaced by a new variable T_a, and the rule T_a → a is added once. Rules with a single terminal, such as A → a, are already allowed and stay the same.

**Break long productions.** A rule with three or more symbols is split into a chain of rules with two symbols each. For example, A → X Y Z becomes A → X C1 and C1 → Y Z. When two rules end the same way, they share the same new variable. In this grammar, both S0 and S use C1 → S T_b.

## Verification

After the last step, the `is_cnf` function checks every rule against the three forms allowed in CNF:

- A → BC, where B and C are variables and neither is the start variable
- A → a, where a is a terminal
- S → ε, only for the start variable and only if the language contains ε

It lists any rule that breaks these forms. The final grammar passes the check.
