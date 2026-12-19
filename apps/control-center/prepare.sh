#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
test "$(git -C vendor/zola rev-parse HEAD)" = "a1390f0f75481ae94a01d06d197e5e7bd83414f4"
mkdir -p .local/control-center
# Do not overwrite existing local edits or credentials.
if test -e .local/control-center/package.json; then echo "Existing workspace; inspect before refreshing" >&2; exit 1; fi
cp -R vendor/zola/. .local/control-center/
rm -f .local/control-center/.git
cp -R apps/control-center/overlay/. .local/control-center/
printf '%s\n' 'Prepared pinned Zola + landlord dashboard. Configure auth before running.'
