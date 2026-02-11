#!/bin/bash
# clean_docs.sh - Clean the built documentation artifacts
# This script removes the site/ directory created by mkdocs build

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

# Colors for output
GREEN='\033[0;32m'
NC='\033[0m' # No Color

echo "Cleaning documentation build artifacts..."

# Ensure we're in the project root
cd "$PROJECT_ROOT"

# Remove the site directory if it exists
if [[ -d "site" ]]; then
    rm -rf "site"
    echo -e "${GREEN}Removed site/ directory${NC}"
else
    echo "No site/ directory found - nothing to clean"
fi

echo -e "${GREEN}Documentation cleanup complete${NC}"
