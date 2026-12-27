# ADR-01. Store spatial data in PostgreSQL with PostGIS

Status: Proposed

## Context
FR-05 needs distance search, and routes, sites and sources are strongly related.

## Decision
Use PostgreSQL with the PostGIS extension.

## Alternatives
- MongoDB with geospatial indexes: supports distance search, but relationships must be checked in application code.
- JSON file: simplest, but unsafe for several editors and without a change history.

## Trade-off
Spatial queries and foreign keys work in one place. The cost is a more complex setup, reduced by Docker. The PoC keeps a JSON file because it only tests routing.
