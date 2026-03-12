#!/bin/bash
# commit.sh - Smart commit script with TDD scoring
# Usage:
#   bash scripts/commit.sh wip                 - WIP commit (no resource tag)
#   bash scripts/commit.sh green <resource_name> - Green commit with [resource: X] tag

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

if [[ $# -lt 1 ]]; then
    echo "Usage: bash scripts/commit.sh wip|green <resource_name>"
    echo "Examples:"
    echo "  bash scripts/commit.sh wip"
    echo "  bash scripts/commit.sh green signature_requests"
    exit 1
fi

COMMIT_TYPE="$1"
RESOURCE_NAME="${2:-}"

# Stage all changes
git -C "$PROJECT_ROOT" add -A

# Get current score
SCORE_LINE=$(bash scripts/score.sh | grep "^SCORE:" || echo "SCORE: N/A")

# Get score details for commit message body
SCORECARD=$(bash scripts/score.sh | sed -n '/^╔/,/^╚/p')

if [[ "$COMMIT_TYPE" == "wip" ]]; then
    # WIP commit: no [resource: X] tag
    COMMIT_MSG="WIP: Work in progress

$SCORECARD

$SCORE_LINE"

elif [[ "$COMMIT_TYPE" == "green" ]]; then
    if [[ -z "$RESOURCE_NAME" ]]; then
        echo "Error: resource_name required for green commits"
        echo "Usage: bash scripts/commit.sh green <resource_name>"
        exit 1
    fi

    COMMIT_MSG="[resource: $RESOURCE_NAME] Implement $RESOURCE_NAME resource

$SCORECARD

$SCORE_LINE"
else
    echo "Error: unknown commit type '$COMMIT_TYPE'"
    echo "Use 'wip' or 'green'"
    exit 1
fi

# Commit with message
git -C "$PROJECT_ROOT" commit -m "$COMMIT_MSG"

echo "✓ Committed: $COMMIT_TYPE"
git -C "$PROJECT_ROOT" log --oneline -1
