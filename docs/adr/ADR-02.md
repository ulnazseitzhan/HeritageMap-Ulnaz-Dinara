# ADR-02. Plan routes with nearest neighbour and 2-opt

Status: Proposed

## Context
FR-06 needs a good visiting order quickly. Checking every order grows too fast as sites are added.

## Decision
Nearest neighbour gives a first route; 2-opt [6] then reverses parts of it while this makes the route shorter.

## Alternatives
- Nearest neighbour only: faster and simpler, but worse in the experiment (6.28% mean excess).
- Held-Karp exact method [7]: always optimal, but time and memory grow exponentially. It is used as the reference.
- External solver library: powerful, but adds a dependency and is harder to explain and test.

## Trade-off
The algorithm is short and testable, but an optimal result is not guaranteed. The largest excess in the experiment was 24.32%, so T-07 will use the exact method for small selections.
