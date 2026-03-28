# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a course scheduling optimization tool for CMU (Carnegie Mellon University) computer science students. It uses linear programming via PuLP to create optimal semester schedules that satisfy course prerequisites, corequisites, and various academic constraints.

## Running the Application

```bash
# Run the course scheduler
python main.py
```

The application reads course data from `data/cmu_courses.csv` and outputs an optimized 8-semester schedule.

## Dependencies

- **PuLP**: Linear programming library for optimization
- **Python 3.13+**: Required Python version
- Uses `uv` for dependency management

Install dependencies:
```bash
uv sync
```

## Architecture

The system is a single-file optimization program (`main.py`) that:

1. **Data Loading**: Parses CSV course data including prerequisites, units, semesters offered, and constraints
2. **Problem Modeling**: Creates a binary linear programming problem where variables represent taking course `c` in semester `s`
3. **Constraint Definition**: Implements academic rules (prerequisites, corequisites, unit limits, first-year requirements)
4. **Optimization**: Maximizes front-loading of courses while minimizing department clustering

### Key Data Structures

- Course data parsed from CSV into dictionaries mapping course codes to:
  - Units, semesters offered, prerequisites, corequisites
  - Special flags: `has_credit`, `first_year`, `mcs_gened`, `not_last_semester`, `force_semester`
- Semester numbering: 1-8 (odd=Fall, even=Spring)
- Decision variables: `x[course, semester]` binary variables

### Optimization Objective

Maximizes: `front_load_expr - alpha * z` where:
- `front_load_expr`: Weighted sum favoring earlier semesters
- `z`: Maximum courses from any department in any semester (minimized to reduce clustering)

### Major Constraints

- Unit limits per semester (36-54 units)
- Course offering constraints (courses only available certain semesters)
- Prerequisite ordering (must take prerequisites before dependent courses)
- Corequisite timing (corequisites taken same semester or earlier)
- First-year course requirements (must be in semesters 1-2)
- MCS GenEd requirements (≥3 in first 2 semesters)

## Data Format

The CSV file (`data/cmu_courses.csv`) contains columns:
- `code`: Course identifier (e.g., "15-122")
- `seasons`: 2-character codes ("Sp"=Spring, "Fa"=Fall)
- `prerequisites`/`corequisites`: Pipe-separated course codes
- Binary flags for special course properties