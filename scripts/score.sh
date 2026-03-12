#!/bin/bash
# score.sh - TDD Scorecard for MCP Dropbox Sign
# Measures: Resources Implemented, Tests Written, Tests Passing, Coverage %

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

# Ensure venv is activated (caller should have done this, but just in case)
if [[ ! -v VIRTUAL_ENV ]]; then
    if [[ -f .venv/bin/activate ]]; then
        source .venv/bin/activate
    fi
fi

# Color codes for box drawing
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Count resources implemented
# A resource is "implemented" if:
# 1. A file exists at src/mcp_dropbox_sign/resources/<resource>.py
# 2. The file contains at least one "def " (function definition)
# 3. A matching test file exists at tests/test_<resource>.py

RESOURCES_IMPLEMENTED=0
RESOURCE_FILES=$(find src/mcp_dropbox_sign/resources -maxdepth 1 -name "*.py" -type f | grep -v __init__.py | sort)

for resource_file in $RESOURCE_FILES; do
    resource_name=$(basename "$resource_file" .py)
    test_file="tests/test_${resource_name}.py"

    # Check if resource has content (at least one function definition)
    if grep -q "^def " "$resource_file" 2>/dev/null; then
        # Check if matching test file exists
        if [[ -f "$test_file" ]]; then
            ((RESOURCES_IMPLEMENTED++))
        fi
    fi
done

# Count tests written
# Count all "def test_" lines across all test files
TESTS_WRITTEN=0
if [[ -d tests ]]; then
    TESTS_WRITTEN=$(grep -r "^def test_" tests/ 2>/dev/null | wc -l || echo 0)
fi

# Count tests passing
# Run pytest in quiet mode, extract pass count
TESTS_PASSING=0
PYTEST_OUTPUT=""
if [[ -d tests && -f tests/__init__.py ]]; then
    # Run pytest with json output or capture output
    PYTEST_OUTPUT=$(python -m pytest tests/ -q --tb=no 2>&1 || true)
    # Extract "X passed" from pytest output
    if echo "$PYTEST_OUTPUT" | grep -q "passed"; then
        TESTS_PASSING=$(echo "$PYTEST_OUTPUT" | grep -oP '\d+(?= passed)' | head -1 || echo 0)
    fi
fi

# Count coverage
# Run pytest-cov and extract TOTAL line percentage
COVERAGE_PERCENT=0
if command -v pytest &> /dev/null && python -m pytest --version &> /dev/null; then
    COV_OUTPUT=$(python -m pytest tests/ --cov=src/mcp_dropbox_sign --cov-report=term-missing 2>&1 || true)
    # Extract TOTAL coverage percentage (e.g., "TOTAL 42 20 52%")
    if echo "$COV_OUTPUT" | grep -q "TOTAL"; then
        COVERAGE_PERCENT=$(echo "$COV_OUTPUT" | grep "TOTAL" | grep -oP '\d+(?=%)' | head -1 || echo 0)
    fi
fi

# Total resources (fixed at 10)
TOTAL_RESOURCES=10

# Format scorecard box
echo ""
echo "╔════════════════════════════════════════════╗"
echo "║   MCP Dropbox Sign — TDD Scorecard        ║"
echo "╠════════════════════════════════════════════╣"
printf "║  Resources Implemented:  %2d / %-2d       ║\n" "$RESOURCES_IMPLEMENTED" "$TOTAL_RESOURCES"
printf "║  Tests Written:              %-2d         ║\n" "$TESTS_WRITTEN"
printf "║  Tests Passing:              %-2d / %-2d   ║\n" "$TESTS_PASSING" "$TESTS_WRITTEN"
printf "║  Coverage (src/):            %-2d%%        ║\n" "$COVERAGE_PERCENT"
echo "╚════════════════════════════════════════════╝"
echo ""

# Machine-readable SCORE line (for commit messages)
echo "SCORE: resources=$RESOURCES_IMPLEMENTED/$TOTAL_RESOURCES tests=$TESTS_WRITTEN passing=$TESTS_PASSING coverage=$COVERAGE_PERCENT%"
