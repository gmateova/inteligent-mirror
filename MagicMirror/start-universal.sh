#!/bin/bash

ACTIVE_USER_FILE="$HOME/mirror-data/active_user.txt"

USER=$(cat "$ACTIVE_USER_FILE" | tr -d '\r' | xargs)

echo "Aktívny používateľ: $USER"
echo "Spúšťam profil..."

bash "$HOME/MagicMirror/start-$USER.sh"
