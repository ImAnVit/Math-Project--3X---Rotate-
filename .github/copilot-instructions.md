# Collatz Sequence Generator - AI Coding Guidelines

## Project Overview
This is a mathematical exploration project implementing a variation of the Collatz conjecture where odd numbers undergo "3x + 1" followed by digit rotation (moving last digit to front). The project focuses on sequence generation and visualization.

## Code Structure Patterns
- **Single-file approach**: Keep mathematical explorations in one Python script unless complexity requires modularization
- **Section organization**: Use comment headers to separate logical sections:
  ```python
  # ---------- Helper function ----------
  # ---------- Generate sequence ----------
  # ---------- Example usage ----------
  # ---------- Plotting ----------
  ```
- **Function documentation**: Include descriptive docstrings for all functions
- **Example integration**: Include runnable examples within the script for immediate testing

## Key Components
- `rotate_number(n)`: Core utility that rotates digits by moving the last digit to the front
- `collatz_rotate_sequence(n0, steps)`: Main generator implementing the "3x + rotate" algorithm
- **Visualization**: Always include matplotlib plotting for sequence analysis

## Development Workflow
- **Execution**: Run directly with `python "script.py"` (note: script names may contain special characters)
- **Dependencies**: Requires `matplotlib` for plotting functionality
- **Output**: Scripts generate both console sequence output and matplotlib visualizations

## Coding Conventions
- Use descriptive variable names (`start_number`, `sequence`, `steps`)
- Include parameter defaults for flexibility (e.g., `steps=1000`)
- Handle edge cases in helper functions (e.g., single-digit numbers in rotation)
- Focus on mathematical clarity over optimization for exploration code

## Mathematical Context
When extending sequences or creating variations:
- Preserve the core Collatz-like structure: even numbers → n//2, odd numbers → transformation
- Document any mathematical modifications or hypotheses being tested
- Include visualization to identify patterns or cycles

## File Naming
Scripts may use descriptive names with special characters (e.g., `# Basic Collatz sequence generator.py`) - maintain this pattern for mathematical explorations.