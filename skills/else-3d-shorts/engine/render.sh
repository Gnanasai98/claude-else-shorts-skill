#!/bin/bash
# usage: render.sh <project> [width=1440] [processes=4]   all frames into <project>/fr, split over processes
set -e; E=$(cd "$(dirname "$0")" && pwd); P=$1; W=${2:-1440}; N=${3:-4}
F=$(python3 -c "import json;print(int((json.load(open('$P/words.json'))[-1][1]+.22)*30)+1)")
for ((k=0;k<N;k++)); do node "$E/shot.js" "$P" range $W "$P/fr" $((F*k/N)) $((F*(k+1)/N)) & done; wait
echo "$(ls "$P/fr" | wc -l) of $F frames"
