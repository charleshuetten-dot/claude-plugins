#!/usr/bin/env bash
# Secret-Check vor git push (Plugin "schutz").
# Prueft nur die hinzugefuegten Zeilen der Commits, die der Push mitnimmt.
# Fund: Exit 2, Claude Code haelt den Push an und zeigt die Meldung.
# Kommentare ohne Umlaute, damit sie unter Windows sauber angezeigt werden.

cat > /dev/null   # Hook-Eingabe (JSON) wird nicht gebraucht

cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree > /dev/null 2>&1 || exit 0

# Vergleichsbasis: Upstream des Zweigs, sonst origin/HEAD, sonst origin/main,
# sonst nur der letzte Commit.
if base=$(git rev-parse --verify -q '@{u}'); then :
elif base=$(git rev-parse --verify -q origin/HEAD); then :
elif base=$(git rev-parse --verify -q origin/main); then :
else base=$(git rev-parse --verify -q HEAD~1) || exit 0
fi

muster='(sk-ant-[A-Za-z0-9_-]{20,}|sk-(proj-)?[A-Za-z0-9_-]{32,}|ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{10,}|jina_[A-Za-z0-9]{20,}|-{5}BEGIN [A-Z ]*PRIVATE KEY|(api[_-]?key|secret|token|passwor[dt])["'"'"']?[[:space:]]*[:=][[:space:]]*["'"'"'][^"'"'"'[:space:]]{12,}["'"'"'])'

funde=$(git diff -U0 "$base"..HEAD 2>/dev/null | awk '
  /^\+\+\+ b\// { datei = substr($0, 7); next }
  /^\+/ && !/^\+\+\+/ { print datei ": " substr($0, 2) }
' | grep -E -i -- "$muster" | head -n 10)

# Dateien, die nie ins Repo gehoeren
heikel=$(git diff --name-only "$base"..HEAD 2>/dev/null | grep -E -i '(^|/)(\.env(\..*)?|.*\.pem|id_rsa|id_ed25519|credentials\.json)$' | grep -v -E '\.env\.(example|sample)$')

if [ -z "$funde" ] && [ -z "$heikel" ]; then
  exit 0
fi

{
  echo "Push angehalten: In den neuen Commits steht etwas, das wie ein Geheimnis aussieht."
  if [ -n "$heikel" ]; then
    echo ""
    echo "Heikle Dateien:"
    echo "$heikel" | sed 's/^/  /'
  fi
  if [ -n "$funde" ]; then
    echo ""
    echo "Fundstellen (gekuerzt):"
    echo "$funde" | cut -c1-90 | sed 's/^/  /'
  fi
  echo ""
  echo "Schluessel gehoeren in Umgebungsvariablen, nicht ins Repo. Commit bereinigen"
  echo "und erneut pushen. Ist es ein Fehlalarm (Platzhalter, oeffentlicher Wert),"
  echo "Charles die Fundstelle zeigen; den Push macht dann er selbst."
} >&2
exit 2
