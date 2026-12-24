#!/bin/bash
set -euo pipefail

# Create a starter configuration for a third-party API integration.
# The generated file contains an environment-variable name, never a secret.

API_NAME="${1:-}"
if [[ ! "$API_NAME" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$ ]]; then
    echo "API name must start with a letter or number and contain only letters, numbers, '_' or '-' (up to 64 characters)." >&2
    exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
PROJECT_ROOT="$(pwd -P)"
INTEGRATIONS_DIR="$PROJECT_ROOT/integrations"
TARGET_DIR="$INTEGRATIONS_DIR/$API_NAME"
CONFIG_FILE="$TARGET_DIR/config.json"

if [[ -L "$INTEGRATIONS_DIR" ]]; then
    echo "Refusing to use a symlinked integrations directory." >&2
    exit 3
fi
if [[ -e "$TARGET_DIR" || -L "$TARGET_DIR" ]]; then
    echo "Integration path already exists. Refusing to overwrite: $TARGET_DIR" >&2
    exit 4
fi

mkdir -p "$INTEGRATIONS_DIR"
mkdir "$TARGET_DIR"
if ! cp "$SCRIPT_DIR/templates/config.template.json" "$CONFIG_FILE"; then
    rmdir "$TARGET_DIR" 2>/dev/null || true
    echo "Could not create the starter configuration." >&2
    exit 5
fi

echo "Created starter configuration: integrations/$API_NAME/config.json"
echo "Set the referenced environment variable through your approved secret manager. Do not place the API key in this file."
