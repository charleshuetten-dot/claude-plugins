---
name: geheimnis-in-datei
enabled: true
event: file
action: warn
conditions:
  - field: content
    operator: regex_match
    pattern: (sk-ant-[A-Za-z0-9_-]{20,}|sk-(proj-)?[A-Za-z0-9_-]{32,}|ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{10,}|jina_[A-Za-z0-9]{20,}|-{5}BEGIN [A-Z ]*PRIVATE KEY|(api[_-]?key|secret|token|passwor[dt])["']?\s*[:=]\s*["'][^"'\s]{12,}["'])
---

**Mögliches Geheimnis in einer Datei.**

In den neuen Inhalt soll etwas geschrieben werden, das wie ein API-Schlüssel, Token, Passwort oder privater Schlüssel aussieht.

- Schlüssel gehören in Umgebungsvariablen (Cloudflare, Netlify) oder in eine Datei, die in `.gitignore` steht – nie in den Quelltext.
- Die Repos werden ausgeliefert: Was im Repo steht, ist öffentlich lesbar.
- Ist es ein Platzhalter oder ein öffentlicher Wert (z. B. eine Agent-ID), Charles kurz darauf hinweisen und weitermachen.
