# ADR-0001: Begin as a modular monolith

- **Status:** Accepted
- **Date:** 2026-07-10

## Context

ALARIUM needs strong domain boundaries but does not yet have the scale or team structure that
justifies a distributed architecture.

## Decision

Use one deployable Python package with explicit modules and protocols. Isolate the execution
boundary logically now and physically before any live adapter is introduced.

## Consequences

Development and testing remain simple. Module APIs must stay disciplined so high-risk or
high-volume components can later be separated without rewriting the domain model.
