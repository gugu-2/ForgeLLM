# Contributing to ForgeLLM

Thank you for your interest in contributing to **ForgeLLM** and **ForgeLM**!

## Development Setup

1. Clone the repository and create a branch from `main`:
   ```bash
   git checkout -b feat/your-feature-name
   ```
2. Install dependencies in editable mode (see [setup/README.md](setup/README.md)):
   ```bash
   pip install -e .
   ```
3. Run the package test suite before opening a Pull Request:
   ```bash
   pytest pkg/llms_from_scratch/tests
   ```
   Or run the offline unit tests directly without network access:
   ```bash
   pytest pkg/llms_from_scratch/tests/test_ch03_offline.py pkg/llms_from_scratch/tests/test_ch04_offline.py pkg/llms_from_scratch/tests/test_ch05_offline.py
   ```

## Pull Request Guidelines

- Keep Pull Requests focused on a single bug fix, feature, or documentation improvement.
- Link related GitHub Issues in your PR description (for example, `Closes #12`).
- Ensure Markdown documentation uses **ForgeLLM** / **ForgeLM** branding and valid local relative links.
