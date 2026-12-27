set -eu
cd "$(dirname "$0")"
py="$PWD/.venv/bin/python"
export OPENBLAS_NUM_THREADS=1
"$py" placements.py
"$py" stations.py nominal
"$py" stations.py stress
cd ../stations/planes/source
for test in maps sensitivity airlimit replay aircheck three four ranktime gapband patch; do
 "$py" "$test.py" > "../$test.log"
done
for family in 0 1; do
 "$py" families.py "$family" > "../family$family.log"
done
"$py" familyread.py
