# CMU Course Scheduler

An optimization tool that creates optimal semester schedules for Carnegie Mellon University computer science students using linear programming (PuLP/CBC solver).

## Setup

**Requirements**: Python 3.13+, [uv](https://docs.astral.sh/uv/)

```bash
# Install dependencies
uv sync

# Run the scheduler
python main.py
```

The scheduler reads `data/cmu_courses.csv` and outputs an optimized 8-semester course plan.

## How It Works

The scheduler models course scheduling as a binary linear programming problem. Each decision variable `x[course, semester]` represents whether a given course is taken in a given semester.

### Optimization Objective

The solver maximizes a combined objective:

```
maximize: front_load_expr - alpha * z
```

- **front_load_expr**: Weighted sum favoring earlier semesters (weights: sem 1-2 = 8, sem 3-4 = 6, sem 5-6 = 4, sem 7 = 2, sem 8 = 1)
- **z**: Maximum number of courses from any single department in any semester (minimized via the `alpha` penalty to spread departments across semesters)

### Constraints

| Constraint | Description |
|---|---|
| Unit limits | 36-54 units per semester |
| Course offering | Courses can only be scheduled in semesters matching their `seasons` |
| Allowed semesters | Courses restricted to specific semesters via `allowed_semesters` |
| Prerequisites | A course's prerequisites must be completed in an earlier semester |
| Corequisites | Corequisites must be taken in the same semester or earlier |
| First-year courses | Must be completed in semesters 1-2 |
| MCS GenEd | At least 3 MCS GenEd courses in the first 2 semesters |
| Not last semester | Flagged courses cannot be taken in semester 8 |
| Force semester | Pin a course to a specific semester |
| Has credit | Courses already completed are excluded from scheduling |

### Semester Mapping

- Odd semesters (1, 3, 5, 7) = Fall
- Even semesters (2, 4, 6, 8) = Spring

## CSV Data Format

The course data lives in `data/cmu_courses.csv`. Each row represents one course.

### Columns

| Column | Type | Description | Example |
|---|---|---|---|
| `code` | string | Course identifier | `15-122` |
| `name` | string | Course title | `Principles of Imperative Computation` |
| `units` | integer | Credit units | `12` |
| `seasons` | string | When the course is offered, as concatenated 2-char codes | `SpFa` |
| `prerequisites` | string | Pipe-separated course codes that must be completed before | `15-112\|21-128` |
| `corequisites` | string | Pipe-separated course codes that must be taken concurrently or before | `15-112\|21-128` |
| `has_credit` | 0/1 | Set to `1` if the student already has credit (course is excluded from scheduling) | `0` |
| `first_year` | 0/1 | Set to `1` if the course must be taken in semesters 1-2 | `1` |
| `mcs_gened` | 0/1 | Set to `1` if the course counts toward the MCS GenEd requirement | `1` |
| `not_last_semester` | 0/1 | Set to `1` if the course cannot be taken in semester 8 | `0` |
| `force_semester` | integer | Force the course into a specific semester (1-8). Set to `0` for no constraint | `3` |
| `allowed_semesters` | string | Concatenated digits representing which semesters the course may be scheduled in. An empty or all-inclusive value (e.g. `12345678`) means no restriction | `5678` |

### Season Codes

Concatenate one or more of these 2-character codes in the `seasons` column:

| Code | Meaning | Maps to semesters |
|---|---|---|
| `Sp` | Spring | 2, 4, 6, 8 |
| `Su` | Summer | (recognized but not currently used in scheduling) |
| `Fa` | Fall | 1, 3, 5, 7 |

A course offered in both Spring and Fall would have `SpFa`. Leave empty for courses with existing credit.

### Example Row

```csv
07-280,Artificial Intelligence & Machine Learning I,12,SpFa,15-122|21-241|21-128,21-122|36-218,0,0,0,0,0,12345678
```

This defines a 12-unit course offered in Spring and Fall, with three prerequisites, two corequisites, no special flags, and no semester restrictions.

## Updating the Dataset

### Adding a New Course

Add a row to `data/cmu_courses.csv` with all 12 columns. Make sure:

1. The `code` matches the CMU course number format (e.g., `15-251`)
2. Any courses listed in `prerequisites` or `corequisites` also exist as rows in the CSV
3. Use pipe (`|`) to separate multiple prerequisites or corequisites
4. Set all binary flags (`has_credit`, `first_year`, `mcs_gened`, `not_last_semester`) to `0` or `1`
5. Set `force_semester` to `0` unless you need to pin it
6. Set `allowed_semesters` to `12345678` (or the specific semesters you want to allow)

### Marking a Course as Completed

Set `has_credit` to `1`. The optimizer will skip scheduling it but still recognize it as satisfied for prerequisite chains.

### Pinning a Course to a Specific Semester

Set `force_semester` to the desired semester number (1-8). This overrides the optimizer's choice for that course.

### Restricting Which Semesters a Course Can Be Taken

Set `allowed_semesters` to only the semester digits you want. For example, `5678` means the course can only be scheduled in semesters 5 through 8 (years 3-4). This works alongside the `seasons` constraint -- a course must satisfy both to be scheduled in a given semester.

### Removing a Course

Delete the row from the CSV. Make sure no other course references it in `prerequisites` or `corequisites`, or remove those references too.

### Changing Prerequisites

Update the `prerequisites` or `corequisites` column. Use pipe (`|`) separators. Ensure all referenced course codes exist in the CSV (either as active courses or with `has_credit=1`).

## Customization

Edit `main.py` to adjust solver parameters:

| Parameter | Location | Default | Description |
|---|---|---|---|
| `max_units` / `min_units` | line 148-149 | 54 / 36 | Unit load limits per semester |
| `semester_weights` | line 68 | `{1:8, 2:8, ..., 8:1}` | Front-loading weights |
| `alpha` | line 162 | 100 | Department clustering penalty |
| `timeLimit` | line 287 | 60 | CBC solver time limit in seconds |

## Output

The scheduler prints each semester's courses with unit counts and flags:

```
Semester 1:
21-241 - Matrices and Linear Transformations (11)
15-122 - Principles of Imperative Computation (12) [GenEd]
...
Total units: 48
```

If no optimal solution is found, check for:
- Impossible prerequisite chains given semester offerings
- Over-constrained semesters (too many forced/first-year courses)
- Conflicting `force_semester` and `allowed_semesters` values
- Unit limits too tight for the number of required courses
