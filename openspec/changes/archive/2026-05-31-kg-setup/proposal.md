# OpenSpec Change: Knowledge Graph Setup (kg-setup)

## Name
kg-setup

## Description
Setup knowledge graph architecture for risKg with SKOS-based vocabularies and triple tables

## Status
draft

## Changes
- Add SKOS-based semantic layer to existing PostgreSQL database
- Introduce triple tables for flexible semantic annotations
- Create Vokabulare for Document Types, Content Categories, and File Roles
- Enable LLM-gestützte Query-Generierung via JSON Query Plans

## Context
See design.md for technical details.

## Dependencies
None (baseline - existing OParl tables preserved)

## Risks
- Performance impact from additional layers (mitigated by read-only mode and CTE optimizations)

## Related Artifacts
- docs/risKg-ideas.md (concept and architecture overview)