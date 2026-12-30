#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

bin="$(mktemp "$ROOT/verifier/.solve.XXXXXXXX")"
trap 'rm -f "$bin"' EXIT

"${CXX:-c++}" -std=c++20 -pedantic -Wall -Wextra -O3 "$ROOT/verifier/solve.cpp" -o "$bin"

mkdir -p "$ROOT/certificates/proofs"

"$bin" 5 2 > "$ROOT/certificates/control.cert"
python3 "$ROOT/verifier/verify.py" "$ROOT/certificates/control.cert" 5 2 4

sed 's/^4 5 1 4 7 8$/4 5 1 9 7 8/' "$ROOT/certificates/control.cert" > "$ROOT/certificates/negative.cert"
if result=$(python3 "$ROOT/verifier/verify.py" "$ROOT/certificates/negative.cert" 5 2 4 2>&1); then
    exit 1
fi
test "$result" = 'REJECT running intersection fails for 4'
echo "EXPECTED $result"

solve_instance() {
    local f="$ROOT/certificates/proofs/P$1_$2.cert.gz"
    "$bin" "$1" "$2" | gzip -n -6 > "$f"
    python3 "$ROOT/verifier/verify.py" "$f" "$1" "$2" "$((2*$2+2))"
}

# Classical k = 1 calibration control (pentagonal prism, tw = 4)
solve_instance 5 1

# Threshold and transition window for k = 2..7
for k in 2 3 4 5 6 7; do
    for ((n=k*(2*k+1)+1; n<=k*(2*k+2)+1; n++)); do
        solve_instance "$n" "$k"
    done
done

# Direct comparison instances at n = 8(2k + 2)^2 for k = 2..8
for k in 2 3 4 5 6 7 8; do
    solve_instance "$((8*(2*k+2)*(2*k+2)))" "$k"
done

python3 "$ROOT/verifier/audit.py"
python3 "$ROOT/verifier/check_p9_p10.py"
