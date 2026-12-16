#!/usr/bin/env bash
# Builds LogiCode for Linux and installs it for the current user (no sudo):
#
#   ~/.local/share/logicode/app/        the Flutter desktop app
#   ~/.local/share/logicode/judge/      the judge server (native exe + problem tests)
#   ~/.local/share/logicode/web/        the web app, served by the judge at http://127.0.0.1:8080
#   ~/.local/bin/logicode               launcher
#   ~/.local/share/applications/        menu entry, with the icon in ~/.local/share/icons
#   ~/.config/systemd/user/logicode-judge.service
#                                       judge on 127.0.0.1:8080, started at login
#
# Run again to update. Remove with: tools/install_linux.sh --uninstall
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$HOME/.local/share/logicode"
APP_ID="uz.logicode.logicode"
DESKTOP="$HOME/.local/share/applications/$APP_ID.desktop"
ICON="$HOME/.local/share/icons/hicolor/512x512/apps/$APP_ID.png"
SERVICE="$HOME/.config/systemd/user/logicode-judge.service"

if [[ "${1:-}" == "--uninstall" ]]; then
  systemctl --user disable --now logicode-judge.service 2>/dev/null || true
  rm -rf "$DEST" "$HOME/.local/bin/logicode" "$DESKTOP" "$ICON" "$SERVICE"
  systemctl --user daemon-reload
  update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
  echo "LogiCode removed."
  exit 0
fi

echo "== Building problems"
(cd "$ROOT/judge" && dart run bin/build.dart | tail -1)

echo "== Building courses"
(cd "$ROOT/judge" && dart run bin/build_course.dart | tail -1)

echo "== Building the desktop app"
(cd "$ROOT/app" && flutter build linux --release | tail -1)

echo "== Building the web app"
(cd "$ROOT/app" && flutter build web --release --no-wasm-dry-run | tail -1)

echo "== Compiling the judge server"
mkdir -p "$DEST/judge"
(cd "$ROOT/judge" && dart compile exe bin/server.dart -o "$DEST/judge/logicode-judge.new" | tail -1)

echo "== Installing into $DEST"
systemctl --user stop logicode-judge.service 2>/dev/null || true
mv "$DEST/judge/logicode-judge.new" "$DEST/judge/logicode-judge"
rm -rf "$DEST/judge/problems" "$DEST/judge/lessons" "$DEST/app" "$DEST/web"
cp -r "$ROOT/judge/data/problems" "$DEST/judge/problems"
cp -r "$ROOT/judge/data/lessons" "$DEST/judge/lessons"
cp -r "$ROOT/app/build/web" "$DEST/web"
cp -r "$ROOT/app/build/linux/x64/release/bundle" "$DEST/app"

mkdir -p "$HOME/.local/bin" "$(dirname "$ICON")" "$(dirname "$DESKTOP")" "$(dirname "$SERVICE")"
ln -sf "$DEST/app/logicode" "$HOME/.local/bin/logicode"
cp "$ROOT/app/web/icons/Icon-512.png" "$ICON"

cat > "$DESKTOP" <<EOF
[Desktop Entry]
Type=Application
Name=LogiCode
GenericName=Algorithm practice
Comment=Algoritmik masalalar: Java, Kotlin, C++, Python, JavaScript
Exec=$DEST/app/logicode
Icon=$APP_ID
Terminal=false
Categories=Development;
Keywords=algorithm;coding;leetcode;dasturlash;
StartupWMClass=$APP_ID
EOF

cat > "$SERVICE" <<EOF
[Unit]
Description=LogiCode judge server (local, for the desktop app)

[Service]
ExecStart=$DEST/judge/logicode-judge
Environment=LC_HOST=127.0.0.1
Environment=LC_PORT=8080
Environment=LC_DATA_DIR=$DEST/judge/problems
Environment=LC_LESSON_DIR=$DEST/judge/lessons
Environment=LC_WEB_DIR=$DEST/web
Restart=on-failure
RestartSec=3

[Install]
WantedBy=default.target
EOF

systemctl --user daemon-reload
systemctl --user enable --now logicode-judge.service
update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
gtk-update-icon-cache -q "$HOME/.local/share/icons/hicolor" 2>/dev/null || true

for _ in $(seq 1 30); do
  if curl -sf http://127.0.0.1:8080/api/health >/dev/null; then
    echo "== Done: LogiCode is in the app menu; the judge runs on 127.0.0.1:8080."
    exit 0
  fi
  sleep 1
done
echo "!! The judge did not answer; see: journalctl --user -u logicode-judge" >&2
exit 1
