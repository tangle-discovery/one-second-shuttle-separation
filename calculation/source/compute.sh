set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python checks.py
g++ -O3 -shared -fPIC front.cpp -o front.so
python fit.py
python ensemble.py
python results.py
