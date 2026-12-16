#!/usr/bin/env bash
# Builds the web version of LogiCode as one folder that runs anywhere with Linux:
#
#   dist/logicode-web/
#     logicode-judge     the judge server (native exe) — also serves the web app at "/"
#     web/               the Flutter web build
#     problems/          problem tests for the judge
#     lessons/           course practice tasks for the judge
#     run.sh             starts it all: ./run.sh  (PORT=8080 by default)
#     README.txt
#   dist/logicode-web.tar.gz   the same folder, packed
#
# The web app talks to the judge on its own origin, so one server is all a site needs.
# The machine needs the same tools as the desktop judge: bubblewrap (bwrap), python3,
# a JDK, kotlinc, g++ and node.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/dist/logicode-web"

echo "== Building problems"
(cd "$ROOT/judge" && dart run bin/build.dart | tail -1)

echo "== Building courses"
(cd "$ROOT/judge" && dart run bin/build_course.dart | tail -1)

echo "== Building the web app"
(cd "$ROOT/app" && flutter build web --release --no-wasm-dry-run | tail -1)

echo "== Compiling the judge server"
rm -rf "$OUT"
mkdir -p "$OUT"
(cd "$ROOT/judge" && dart compile exe bin/server.dart -o "$OUT/logicode-judge" | tail -1)

cp -r "$ROOT/app/build/web" "$OUT/web"
cp -r "$ROOT/judge/data/problems" "$OUT/problems"
cp -r "$ROOT/judge/data/lessons" "$OUT/lessons"

cat > "$OUT/run.sh" <<'RUN'
#!/usr/bin/env bash
# Starts LogiCode for the web: the judge API and the web app on one port.
#   ./run.sh                 → http://0.0.0.0:8080
#   PORT=9000 ./run.sh       → another port
#   HOST=127.0.0.1 ./run.sh  → only this computer
# Behind a reverse proxy (nginx, Caddy) set TRUST_PROXY=1 so rate limits see real client IPs.
cd "$(dirname "$0")"
export LC_HOST="${HOST:-0.0.0.0}"
export LC_PORT="${PORT:-8080}"
export LC_DATA_DIR="$PWD/problems"
export LC_LESSON_DIR="$PWD/lessons"
export LC_WEB_DIR="$PWD/web"
export LC_TRUST_PROXY="${TRUST_PROXY:-0}"
exec ./logicode-judge
RUN
chmod +x "$OUT/run.sh"

cat > "$OUT/README.txt" <<'TXT'
LogiCode — web versiya

Ishga tushirish:
    ./run.sh
Keyin brauzerda oching: http://<server-manzili>:8080

Sozlamalar (muhit o'zgaruvchilari):
    PORT=9000 ./run.sh        boshqa port
    HOST=127.0.0.1 ./run.sh   faqat shu kompyuterdan kirish
    TRUST_PROXY=1 ./run.sh    nginx/Caddy orqasida ishlaganda

Serverda kerak bo'ladigan dasturlar (yechimlarni tekshirish uchun):
    bubblewrap (bwrap), python3, JDK 21, kotlinc, g++, node

Bitta server ham API ni (/api/...), ham web ilovani (/) beradi.
TXT

(cd "$ROOT/dist" && tar -czf logicode-web.tar.gz logicode-web)
echo "== Done: $OUT"
du -sh "$OUT" "$ROOT/dist/logicode-web.tar.gz"
