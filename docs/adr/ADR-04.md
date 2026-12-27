# ADR-04. Build one modular server application

Status: Proposed

## Context
Two developers have six weeks for implementation and testing.

## Decision
One FastAPI application with separate catalogue, routing, distance and access modules.

## Alternatives
- Microservices: independent deployment, but extra network calls, configuration and monitoring.
- Logic in the browser: a smaller server, but editing and data checks would not be protected.

## Trade-off
Deployment and testing are simpler. Modules cannot be scaled separately, which is acceptable for a pilot.
