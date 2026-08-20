#!/bin/bash
set -o errexit -o nounset -o pipefail
cd "$(dirname "$0")/.."

glyphs_file=${FIRACODE_GLYPHS_FILE:-"FiraCode.glyphs"}

code_blocks=()

for feat in "$@"; do

	file="features/${feat}.fea"
	if [ ! -f "${file}" ]; then
		echo "Error: No file for feature ${feat} found!" >&2
		exit 1
	fi

	# don't grab the "lookup" surroundings or comments or whitespace lines
	code="$(grep -v '^[[:space:]]*lookup\|^[[:space:]]*}\|^[[:space:]]*#\|^[[:space:]]*$' "${file}")" \
		|| { echo "Error: No code for feature ${feat} found!" >&2; exit 1; }

	code_blocks+=("$(tr '\n' ' ' <<< "${code}")")
done

python -c '
import sys, re

glyphs_file = sys.argv[1]
code_to_add = sys.argv[2]

with open(glyphs_file, "r", encoding="utf-8") as f:
    content = f.read()

pattern = r"(code\s*=\s*\"[^\"]*?)(\";\s*tag\s*=\s*calt;)"
content = re.sub(pattern, lambda m: m.group(1) + "\n" + code_to_add.replace("\\", "\\\\") + m.group(2), content, count=1)

with open(glyphs_file, "w", encoding="utf-8") as f:
    f.write(content)
' "${glyphs_file}" "${code_blocks[*]}"

