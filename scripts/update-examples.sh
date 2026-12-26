#!/usr/bin/env bash
# Write examples/ again from the C templates and examples/values.json.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
for template in c_library c_application; do
  mapfile -t values < <(python3 -c '
import json, sys
for name, value in json.load(open("examples/values.json"))[sys.argv[1]].items():
    print(f"--set\n{name}={value}")' "$template")
  # Make the new copy first, so a failure leaves the old one in place.
  new=$(mktemp -d)
  python3 tools/new_project.py "$template" "$new" "${values[@]}"
  rm -rf "examples/$template"
  mv "$new" "examples/$template"
  chmod 755 "examples/$template"
done
