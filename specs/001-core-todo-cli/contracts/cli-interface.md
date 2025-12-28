# CLI Interface Contract: Phase I Core Todo Logic & CLI

**Feature**: 001-core-todo-cli
**Date**: 2025-12-28

## Overview

This document defines the command-line interface contract for the Todo application.

## Application Entry Point

```bash
# Via Python module
python -m todo_app <command> [options]

# Via installed command (after pip install)
todo <command> [options]
```

## Commands

### 1. `add` - Create a New Task

**Usage**:
```bash
todo add --title "Task title" [--description "Optional description"]
todo add -t "Task title" [-d "Optional description"]
```

**Arguments**:
| Argument | Short | Required | Description |
|----------|-------|----------|-------------|
| `--title` | `-t` | Yes | Task title (1-200 chars) |
| `--description` | `-d` | No | Task description |

**Success Output**:
```
┌─────────────────────────────────────────────────────────────┐
│ Task created successfully                                    │
│                                                              │
│ ID: a1b2c3d4-e5f6-4789-abcd-ef0123456789                    │
│ Title: Buy groceries                                         │
└─────────────────────────────────────────────────────────────┘
```

**Error Cases**:
| Condition | Exit Code | Error Message |
|-----------|-----------|---------------|
| Empty title | 1 | "Error: Title cannot be empty" |
| Title > 200 chars | 1 | "Error: Title must be 200 characters or less" |
| Missing --title | 2 | argparse usage error |

---

### 2. `list` - View All Tasks

**Usage**:
```bash
todo list
```

**Arguments**: None

**Success Output (with tasks)**:
```
┌──────────┬───────────────────────────────┬──────────┬─────────────────────┐
│ ID       │ Title                         │ Status   │ Created             │
├──────────┼───────────────────────────────┼──────────┼─────────────────────┤
│ a1b2c3d4 │ Buy groceries                 │ Pending  │ 2025-12-28 10:30    │
│ b2c3d4e5 │ Call mom                      │ Done     │ 2025-12-28 09:00    │
│ c3d4e5f6 │ Review pull request           │ Pending  │ 2025-12-28 11:15    │
└──────────┴───────────────────────────────┴──────────┴─────────────────────┘
```

**Success Output (empty)**:
```
┌─────────────────────────────────────────────────────────────┐
│ No tasks found. Add one with: todo add --title "Your task"  │
└─────────────────────────────────────────────────────────────┘
```

**Status Colors**:
- `Pending`: Yellow (`[yellow]Pending[/yellow]`)
- `Done`: Green (`[green]Done[/green]`)

**Table Columns**:
| Column | Source | Format |
|--------|--------|--------|
| ID | `task.id` | First 8 characters |
| Title | `task.title` | Truncated to 30 chars with "..." if longer |
| Status | `task.completed` | "Done" or "Pending" |
| Created | `task.created_at` | "YYYY-MM-DD HH:MM" |

---

### 3. `complete` - Mark Task as Done

**Usage**:
```bash
todo complete <task_id>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| `task_id` | Yes | Full UUID or partial ID (8+ chars) |

**Success Output**:
```
┌─────────────────────────────────────────────────────────────┐
│ Task marked as complete                                      │
│                                                              │
│ Title: Buy groceries                                         │
└─────────────────────────────────────────────────────────────┘
```

**Error Cases**:
| Condition | Exit Code | Error Message |
|-----------|-----------|---------------|
| ID < 8 chars | 1 | "Error: Task ID must be at least 8 characters" |
| No match | 1 | "Error: No task found matching 'xyz'" |
| Multiple matches | 1 | "Error: Multiple tasks match 'a1b2c3d4'. Please provide more characters." |

---

### 4. `incomplete` - Mark Task as Pending

**Usage**:
```bash
todo incomplete <task_id>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| `task_id` | Yes | Full UUID or partial ID (8+ chars) |

**Success Output**:
```
┌─────────────────────────────────────────────────────────────┐
│ Task marked as incomplete                                    │
│                                                              │
│ Title: Buy groceries                                         │
└─────────────────────────────────────────────────────────────┘
```

**Error Cases**: Same as `complete` command.

---

### 5. `update` - Modify a Task

**Usage**:
```bash
todo update <task_id> [--title "New title"] [--description "New description"]
todo update <task_id> [-t "New title"] [-d "New description"]
```

**Arguments**:
| Argument | Short | Required | Description |
|----------|-------|----------|-------------|
| `task_id` | - | Yes | Full UUID or partial ID (8+ chars) |
| `--title` | `-t` | No | New title (1-200 chars) |
| `--description` | `-d` | No | New description (empty string clears) |

**Note**: At least one of `--title` or `--description` must be provided.

**Success Output**:
```
┌─────────────────────────────────────────────────────────────┐
│ Task updated successfully                                    │
│                                                              │
│ Title: Buy groceries and milk                               │
└─────────────────────────────────────────────────────────────┘
```

**Error Cases**:
| Condition | Exit Code | Error Message |
|-----------|-----------|---------------|
| ID < 8 chars | 1 | "Error: Task ID must be at least 8 characters" |
| No match | 1 | "Error: No task found matching 'xyz'" |
| Multiple matches | 1 | "Error: Multiple tasks match 'a1b2c3d4'. Please provide more characters." |
| Empty title | 1 | "Error: Title cannot be empty" |
| Title > 200 chars | 1 | "Error: Title must be 200 characters or less" |
| No updates provided | 1 | "Error: Provide --title or --description to update" |

---

### 6. `delete` - Remove a Task

**Usage**:
```bash
todo delete <task_id>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| `task_id` | Yes | Full UUID or partial ID (8+ chars) |

**Success Output**:
```
┌─────────────────────────────────────────────────────────────┐
│ Task deleted successfully                                    │
│                                                              │
│ Title: Buy groceries                                         │
└─────────────────────────────────────────────────────────────┘
```

**Error Cases**: Same as `complete` command.

---

## Global Options

| Option | Description |
|--------|-------------|
| `--help`, `-h` | Show help message |
| `--version`, `-V` | Show version number |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Application error (validation, not found, etc.) |
| 2 | Command-line usage error (argparse) |

## Error Panel Format

All errors are displayed in a red-bordered panel:

```
┌─────────────────────────────────────────────────────────────┐
│ Error: [error message here]                                  │
└─────────────────────────────────────────────────────────────┘
```

Using rich markup: `Panel("[red]Error: {message}[/red]", border_style="red")`
