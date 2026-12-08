#!/usr/bin/env bash
# Fetch the LinkerHand URDF repository (Apache-2.0) at a pinned commit into ext/.
# Only needed to regenerate assets/x_grippers/linkerhand_l10/ from source.
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEST="${REPO_ROOT}/ext/linkerhand-urdf"
COMMIT="49f26021b0a91ff5c33150df22970c07bb548672"
if [ ! -d "${DEST}/.git" ]; then
  git clone https://github.com/linker-bot/linkerhand-urdf "${DEST}"
fi
git -C "${DEST}" fetch --quiet origin "${COMMIT}" || true
git -C "${DEST}" checkout --quiet "${COMMIT}"
echo "linkerhand-urdf @ ${COMMIT} -> ${DEST}"
