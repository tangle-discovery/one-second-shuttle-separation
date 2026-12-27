set -eu
cd "$(dirname "$0")"
python stage.py
npm install --prefix . --no-save three@0.160.1 esbuild@0.25.5 fflate@0.8.2
python -m venv .venv
.venv/bin/python -m pip install numpy==2.4.4 scipy==1.17.1
.venv/bin/python checks.py
g++ -O3 -shared -fPIC front.cpp -o front.so
export OPENBLAS_NUM_THREADS=1
.venv/bin/python fit.py
.venv/bin/python ensemble.py
.venv/bin/python results.py
.venv/bin/python reading.py
.venv/bin/python recovery.py
.venv/bin/python recovery2.py
.venv/bin/python edges.py
.venv/bin/python rounding.py
.venv/bin/python window.py

.venv/bin/python heat.py
mkdir -p ../recalculated
.venv/bin/python forecast.py
.venv/bin/python tare.py
.venv/bin/python arm.py
.venv/bin/python maps.py
.venv/bin/python sensitivity.py
.venv/bin/python airlimit.py
.venv/bin/python replay.py
.venv/bin/python aircheck.py
.venv/bin/python three.py
.venv/bin/python four.py
.venv/bin/python ranktime.py
.venv/bin/python gapband.py
.venv/bin/python ../review/balance/check.py > ../review/balance/checks.json
.venv/bin/python weight.py 2
.venv/bin/python weight.py 3
.venv/bin/python -B ../conservation/audit.py --pilot
.venv/bin/python -B ../conservation/audit.py
.venv/bin/python level.py
.venv/bin/python level_arcs.py
.venv/bin/python port.py
.venv/bin/python erosion.py
.venv/bin/python histories.py 0
.venv/bin/python histories.py 1
.venv/bin/python limit.py
bash planeRun.sh
node build.cjs
if [ "${MEDIA:-0}" = 1 ]; then
 npm install --prefix . --no-save three@0.160.1 esbuild@0.25.5 fflate@0.8.2 playwright-core@1.52.0
 node film.cjs
fi
