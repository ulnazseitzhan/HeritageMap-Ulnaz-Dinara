# ADR-03. Get road distances from a self-hosted OSRM service

Status: Proposed

## Context
FR-14 needs road distances. A straight line ignores rivers and missing roads.

## Decision
OSRM with a Kazakhstan map extract; if it fails, straight-line distance multiplied by 1.3.

## Alternatives
- Commercial distance API: easy to start, but the cost depends on use and an API key must be protected.
- Straight-line distance only: no dependency, but unreliable for real trips.

## Trade-off
There is no fee per request, but the server needs more memory (R-02). The factor 1.3 is an assumption and will be compared with OSRM results in week 6.
