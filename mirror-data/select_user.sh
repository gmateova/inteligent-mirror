#!/bin/bash

echo ""
echo "Kto stojí pred zrkadlom?"
echo "Napíš: tomas alebo gabika"
echo ""

#!/bin/bash

DB="$HOME/mirror-data/mirror.db"
ACTIVE_USER_FILE="$HOME/mirror-data/active_user.txt"

if [ ! -f "$DB" ]; then
  echo "❌ Databáza neexistuje: $DB"
  exit 1
fi

# Načítaj mená používateľov z DB
USERS=$(sqlite3 "$DB" "SELECT name FROM users ORDER BY id;")

if [ -z "$USERS" ]; then
  echo "❌ V databáze nie sú žiadni používatelia."
  exit 1
fi

echo ""
echo "Dostupní používatelia (z databázy):"
echo "$USERS" | sed 's/^/ - /'
echo ""

read -p "Kto stojí pred zrkadlom? " USER

USER=$(echo "$USER" | tr -d '\r' | xargs | tr '[:upper:]' '[:lower:]')

# Over, či zadané meno existuje v DB
FOUND=$(sqlite3 "$DB" "SELECT COUNT(*) FROM users WHERE name='$USER';")

if [ "$FOUND" -eq 0 ]; then
  echo ""
  echo "❌ Používateľ '$USER' nie je v databáze."
  echo "Skús jedno z týchto mien:"
  echo "$USERS" | sed 's/^/ - /'
  echo ""
  exit 1
fi

echo "$USER" > "$ACTIVE_USER_FILE"

echo ""
echo "✅ Nastavené active_user = $USER"
echo "▶ Spúšťam MagicMirror profil..."
echo ""

"$HOME/MagicMirror/start-universal.sh"
