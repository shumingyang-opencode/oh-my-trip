#!/usr/bin/env bash
set -euo pipefail

# oh-my-trip installer
# Installs this repo's skills into ~/.agents/skills (--global) or
# <project>/.agents/skills (--project), after verifying the required
# upstream dependency (mattpocock/skills: grilling + research).

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

SCOPE=""
PROJECT_DIR=""
MODE="copy"          # copy | link
ACTION="install"     # install | list | uninstall
DRY_RUN=0
FORCE=0
SKIP_MATT_CHECK=0

usage() {
  cat <<'EOF'
Usage: install.sh (--global | --project DIR) [options]

Options:
  --global              Install to ~/.agents/skills/
  --project DIR         Install to DIR/.agents/skills/
  --copy                Copy skill files (default; editable per project)
  --link                Symlink skills to this repo (dev; git pull updates)
  --list                List installed oh-my-trip skills and exit
  --uninstall           Remove installed oh-my-trip skills and exit
  --dry-run             Print actions without changing anything
  --force               Overwrite conflicting existing skills (backup kept)
  --skip-matt-check     Skip the mattpocock/skills dependency check
  -h, --help            Show this help

Examples:
  ./scripts/install.sh --global
  ./scripts/install.sh --project ../my-trip-planning
  ./scripts/install.sh --project . --link
EOF
}

die() { echo "error: $*" >&2; exit 1; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --global) SCOPE="global"; shift ;;
    --project) SCOPE="project"; PROJECT_DIR="${2:?--project requires a directory}"; shift 2 ;;
    --copy) MODE="copy"; shift ;;
    --link) MODE="link"; shift ;;
    --list) ACTION="list"; shift ;;
    --uninstall) ACTION="uninstall"; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    --force) FORCE=1; shift ;;
    --skip-matt-check) SKIP_MATT_CHECK=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) die "unknown argument: $1 (see --help)" ;;
  esac
done

[[ -n "$SCOPE" ]] || die "specify --global or --project DIR (see --help)"

# ---- collect skill dirs -------------------------------------------------
SKILL_NAMES=()
SKILL_SRCS=()
while IFS= read -r -d '' skill_md; do
  src="$(dirname "$skill_md")"
  SKILL_SRCS+=("$src")
  SKILL_NAMES+=("$(basename "$src")")
done < <(find "$REPO_DIR/skills" -name SKILL.md -not -path '*/node_modules/*' -print0 | sort -z)

[[ ${#SKILL_NAMES[@]} -gt 0 ]] || die "no skills found under $REPO_DIR/skills"

# ---- destination --------------------------------------------------------
case "$SCOPE" in
  global) DEST="$HOME/.agents/skills" ;;
  project)
    [[ -d "$PROJECT_DIR" ]] || die "project dir not found: $PROJECT_DIR"
    DEST="$(cd "$PROJECT_DIR" && pwd)/.agents/skills"
    ;;
esac

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] $*"
  else
    echo "+ $*"
    "$@"
  fi
}

# ---- list / uninstall ---------------------------------------------------
if [[ "$ACTION" == "list" ]]; then
  echo "Skills in $DEST:"
  found=0
  for name in "${SKILL_NAMES[@]}"; do
    if [[ -e "$DEST/$name" ]]; then
      echo "  $name"
      found=1
    fi
  done
  [[ "$found" -eq 1 ]] || echo "  (none)"
  exit 0
fi

if [[ "$ACTION" == "uninstall" ]]; then
  for name in "${SKILL_NAMES[@]}"; do
    target="$DEST/$name"
    if [[ -e "$target" || -L "$target" ]]; then
      run rm -rf "$target"
      echo "removed $name"
    fi
  done
  echo "uninstall done: $DEST"
  exit 0
fi

# ---- Matt dependency preflight ------------------------------------------
# Required upstream skills: grilling, research (model-invoked in
# mattpocock/skills). Accept any common harness location in either scope.
check_matt() {
  local missing=()
  local name root
  for name in grilling research; do
    local found=0
    local roots=(
      "$DEST"
      "$HOME/.agents/skills"
      "$HOME/.claude/skills"
      "$HOME/.config/opencode/skills"
    )
    if [[ "$SCOPE" == "project" ]]; then
      roots+=("$(cd "$PROJECT_DIR" && pwd)/.claude/skills")
      roots+=("$(cd "$PROJECT_DIR" && pwd)/.opencode/skills")
    fi
    for root in "${roots[@]}"; do
      if [[ -f "$root/$name/SKILL.md" ]]; then
        found=1
        break
      fi
    done
    [[ "$found" -eq 1 ]] || missing+=("$name")
  done

  if [[ ${#missing[@]} -gt 0 ]]; then
    cat >&2 <<EOF
error: required upstream skills not found: ${missing[*]}

oh-my-trip depends on Matt Pocock's skills (grilling, research).
Install them first, into the same scope:

  # skills.sh (all harnesses)
  npx skills add mattpocock/skills -g     # global
  npx skills add mattpocock/skills        # current project

  # Claude Code alternative
  claude plugin install mattpocock-skills@claude-plugins-official

Details: https://github.com/shumingyang-opencode/oh-my-trip/blob/main/.agents/dependencies.md

Re-run this installer afterwards, or pass --skip-matt-check to bypass (not recommended).
EOF
    return 1
  fi
  echo "mattpocock/skills dependency: grilling + research found"
}

if [[ "$SKIP_MATT_CHECK" -eq 0 ]]; then
  check_matt
else
  echo "warning: --skip-matt-check given, skipping dependency check" >&2
fi

# ---- install ------------------------------------------------------------
run mkdir -p "$DEST"

installed=0
skipped=0
for i in "${!SKILL_NAMES[@]}"; do
  name="${SKILL_NAMES[$i]}"
  src="${SKILL_SRCS[$i]}"
  target="$DEST/$name"

  if [[ -e "$target" || -L "$target" ]]; then
    # Idempotency: identical copy or correct symlink -> skip.
    if [[ "$MODE" == "link" && -L "$target" && "$(readlink "$target")" == "$src" ]]; then
      echo "skip $name (already linked)"
      skipped=$((skipped + 1))
      continue
    fi
    if [[ "$MODE" == "copy" && -d "$target" && ! -L "$target" ]] && diff -qr "$src" "$target" >/dev/null 2>&1; then
      echo "skip $name (already installed, identical)"
      skipped=$((skipped + 1))
      continue
    fi
    if [[ "$FORCE" -eq 0 ]]; then
      echo "conflict $name: exists at $target and differs; re-run with --force to overwrite" >&2
      skipped=$((skipped + 1))
      continue
    fi
    backup="$target.bak.$(date +%Y%m%d%H%M%S)"
    run mv "$target" "$backup"
    echo "backup $name -> $backup"
  fi

  if [[ "$MODE" == "link" ]]; then
    run ln -s "$src" "$target"
    echo "linked $name -> $src"
  else
    run cp -R "$src" "$target"
    echo "copied $name"
  fi
  installed=$((installed + 1))
done

echo
echo "done: scope=$SCOPE mode=$MODE dest=$DEST installed=$installed skipped=$skipped"

# Optional-but-recommended: archify (HTML itinerary page). Detect only; never auto-install.
ARCHIFY_FOUND=0
for root in "$DEST" "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.config/opencode/skills"; do
  [[ -f "$root/archify/SKILL.md" ]] && ARCHIFY_FOUND=1 && break
done
if [[ "$ARCHIFY_FOUND" -eq 1 ]]; then
  echo "optional archify skill: found (HTML itinerary pages enabled)"
else
  echo "optional but recommended: archify (for interactive HTML itinerary pages after freeze)"
  echo "  install (same scope, your agent): npx -y skills@latest add https://archify.si --list --full-depth"
  echo "  details: https://github.com/tt-a1i/archify (see llms.txt) — not required; pages degrade to text without it"
fi

echo "next: run /plan-trip in your agent (first run performs setup and creates TRIP.md)"
