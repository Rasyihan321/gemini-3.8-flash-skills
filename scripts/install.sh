#!/usr/bin/env bash
# Install the thinking-pattern skills/prompts.
# Usage: ./scripts/install.sh [copilot|claude|antigravity|gemini|all] [id|en|both]
set -euo pipefail
target="${1:-copilot}"; lang="${2:-both}"
repo="$(cd "$(dirname "$0")/.." && pwd)"
case "$lang" in
  id) skills=(pola-pikir) ;;
  en) skills=(thinking-pattern) ;;
  both) skills=(pola-pikir thinking-pattern) ;;
  *) echo "lang must be id|en|both" >&2; exit 1 ;;
esac

install_skills() {
  for s in "${skills[@]}"; do
    mkdir -p "$1/$s"
    cp "$repo/skills/$s/SKILL.md" "$1/$s/"
    echo "OK  skill '$s' -> $1/$s"
  done
}

install_gemini() {
  local plang=en; [ "$lang" = id ] && plang=id
  local file="$HOME/.gemini/GEMINI.md"
  mkdir -p "$HOME/.gemini"; touch "$file"
  local content
  content="$(sed '/<!-- thinking-pattern:begin -->/,/<!-- thinking-pattern:end -->/d' "$file")"
  if [ -n "$content" ]; then printf '%s\n\n' "$content" > "$file"; else : > "$file"; fi
  { printf '<!-- thinking-pattern:begin -->\n'; cat "$repo/prompts/system-prompt.$plang.md"; printf '<!-- thinking-pattern:end -->\n'; } >> "$file"
  echo "OK  prompt ($plang) -> $file"
}

case "$target" in
  copilot) install_skills "$HOME/.copilot/skills" ;;
  claude)  install_skills "$HOME/.claude/skills" ;;
  antigravity) install_skills "$HOME/.gemini/config/skills" ;;
  gemini)  install_gemini ;;
  all)     install_skills "$HOME/.copilot/skills"; install_skills "$HOME/.claude/skills"; install_skills "$HOME/.gemini/config/skills"; install_gemini ;;
  *) echo "target must be copilot|claude|antigravity|gemini|all" >&2; exit 1 ;;
esac
