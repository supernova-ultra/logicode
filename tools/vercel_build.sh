#!/usr/bin/env bash
# Builds the Flutter web app on Vercel (vercel.json runs this from the repo root).
# Vercel has no Flutter, so this fetches the pinned SDK first.
#
# Set JUDGE_URL in Vercel's environment variables to the public address of your
# judge server (for example https://judge.example.com). Without it the app still
# shows problems and lessons, but running and checking code will not work,
# because Vercel hosts only static files and cannot run the judge.
set -euo pipefail

FLUTTER_VERSION=3.44.0
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SDK="$ROOT/.flutter-sdk"

if [ ! -x "$SDK/bin/flutter" ]; then
  git clone --depth 1 --branch "$FLUTTER_VERSION" https://github.com/flutter/flutter.git "$SDK"
fi
export PATH="$SDK/bin:$PATH"
flutter config --no-analytics >/dev/null
flutter --version

cd "$ROOT/app"
flutter pub get
DEFINES=()
if [ -n "${JUDGE_URL:-}" ]; then DEFINES+=("--dart-define=JUDGE_URL=$JUDGE_URL"); fi
flutter build web --release --no-wasm-dry-run "${DEFINES[@]}"
