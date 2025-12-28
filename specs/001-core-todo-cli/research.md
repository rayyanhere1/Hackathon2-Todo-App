# Research: Phase I Core Todo Logic & CLI

**Feature**: 001-core-todo-cli
**Date**: 2025-12-28
**Status**: Complete

## Overview

This document captures research findings and technology decisions for the Todo CLI application.

## Technology Decisions

### 1. Python Version: 3.13+

**Decision**: Use Python 3.13 or higher as specified in constitution.

**Rationale**:
- Required by constitution (Principle III)
- Access to latest type hinting features (e.g., `type` keyword, improved generics)
- Better performance with optimizations in 3.13
- `uv` package manager has excellent 3.13 support

**Alternatives Considered**:
- Python 3.11/3.12: Rejected - constitution mandates 3.13+

### 2. Data Validation: Pydantic v2

**Decision**: Use Pydantic v2 for all data models.

**Rationale**:
- Required by constitution (Principle IV)
- Native support for UUID fields
- Built-in datetime handling
- Field validators for title length constraints
- Excellent error messages for validation failures

**Alternatives Considered**:
- dataclasses: Rejected - no built-in validation
- attrs: Rejected - Pydantic specified in constitution

### 3. CLI Output: rich Library

**Decision**: Use rich for all console output formatting.

**Rationale**:
- Required by constitution (Principle V)
- `Table` class for task listing
- `Panel` class for error messages
- Built-in color support with markup syntax
- Cross-platform terminal compatibility

**Alternatives Considered**:
- Plain print(): Rejected - constitution requires professional UI
- colorama: Rejected - rich provides more features

### 4. CLI Framework: argparse (stdlib)

**Decision**: Use Python's built-in argparse for command parsing.

**Rationale**:
- No additional dependency required
- Sufficient for simple subcommand structure
- Well-documented and stable
- Automatic help generation

**Alternatives Considered**:
- click: More elegant API but adds dependency
- typer: Depends on click, adds two dependencies
- argparse chosen for simplicity and zero external deps for CLI parsing

### 5. Storage: In-Memory Dict

**Decision**: Use `dict[UUID, Task]` for O(1) lookups by ID.

**Rationale**:
- Required by constitution (Principle VI - in-memory only)
- O(1) lookup, insert, delete by UUID key
- Simple iteration for partial ID matching
- No external dependencies

**Alternatives Considered**:
- List: Rejected - O(n) lookup by ID
- SQLite in-memory: Rejected - unnecessary complexity for Phase I

### 6. Testing: pytest

**Decision**: Use pytest with pytest-cov for testing.

**Rationale**:
- Required by constitution (Technology Standards)
- Fixture-based testing for service/storage setup
- Parameterized tests for validation edge cases
- Coverage reporting for quality assurance

**Alternatives Considered**:
- unittest: More verbose, less feature-rich
- pytest selected per constitution

### 7. Package Manager: uv

**Decision**: Use uv for environment and dependency management.

**Rationale**:
- Required by constitution (Principle III)
- Fast dependency resolution
- Lock file support for reproducibility
- Modern replacement for pip/pip-tools

## Partial ID Matching Research

### UUID v4 Characteristics

- 32 hexadecimal characters (128 bits)
- Format: `xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx`
- Version 4 uses random bits (except version/variant markers)
- First 8 characters = 32 bits = 4.3 billion combinations

### Collision Analysis

For N tasks with 8-character partial ID matching:

| Tasks | Collision Probability |
|-------|----------------------|
| 10 | ~0.000001% |
| 100 | ~0.0001% |
| 1000 | ~0.01% |

**Conclusion**: 8 characters provides excellent uniqueness for typical todo list sizes (< 1000 tasks). Edge case of collisions handled by requiring more specific input.

### Algorithm Complexity

- Full UUID lookup: O(1) via dict key
- Partial ID matching: O(n) where n = number of tasks
- Acceptable for < 1000 tasks (< 1ms expected)

## Dependencies Summary

### Runtime Dependencies

```toml
[project]
dependencies = [
    "pydantic>=2.0.0",
    "rich>=13.0.0",
]
```

### Development Dependencies

```toml
[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-cov>=4.0.0",
    "ruff>=0.1.0",
    "mypy>=1.8.0",
]
```

## Resolved Clarifications

All technical decisions align with constitution requirements. No open clarifications remain.

| Item | Resolution |
|------|------------|
| Python version | 3.13+ (per constitution) |
| Data validation | Pydantic v2 (per constitution) |
| CLI output | rich library (per constitution) |
| Storage | In-memory dict (per constitution) |
| Testing | pytest (per constitution) |
| Package manager | uv (per constitution) |
