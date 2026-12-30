#!/bin/sh
# Rebuilds the web export and (re)installs the Firebase Hosting config,
# since the Ren'Py web builder wipes and recreates the destination folder
# on every run.
#
# Usage: ./build_web.sh
#   (edit SDK below if your Ren'Py SDK lives somewhere else)

set -e

SDK="${RENPY_SDK:-$HOME/Documents/renpy-8.5.3-sdk}"
PROJECT="$(cd "$(dirname "$0")" && pwd)"
DEST="${PROJECT}-web"

# Guard against leftover headless-test harness files (source or compiled)
# getting bundled into a real deploy -- this has shipped as a live bug
# twice now, each time from a stray _visual_test.rpyc left behind after
# deleting the .rpy source. Refuse to build rather than risk a third.
STRAY=$(find "$PROJECT/game" -maxdepth 1 -iname "_visual_test*" 2>/dev/null)
if [ -n "$STRAY" ]; then
  echo "ERROR: found leftover test harness file(s), refusing to build:"
  echo "$STRAY"
  echo "Delete these (both .rpy and .rpyc) before building."
  exit 1
fi

(cd "$SDK" && ./renpy.sh launcher web_build "$PROJECT" --destination "$DEST")

cat > "$DEST/firebase.json" << 'EOF'
{
  "hosting": {
    "public": ".",
    "ignore": [
      "firebase.json",
      "**/.*"
    ],
    "headers": [
      {
        "source": "**/*.wasm",
        "headers": [
          { "key": "Content-Type", "value": "application/wasm" },
          { "key": "Cache-Control", "value": "public, max-age=31536000, immutable" }
        ]
      },
      {
        "source": "**/*.data",
        "headers": [
          { "key": "Cache-Control", "value": "public, max-age=31536000, immutable" }
        ]
      },
      {
        "source": "service-worker.js",
        "headers": [
          { "key": "Cache-Control", "value": "no-cache" }
        ]
      }
    ],
    "rewrites": []
  }
}
EOF

# --- Replace default Ren'Py icons with custom icon ---
ICON_SRC="$PROJECT/game/web-icon.png"
if [ -f "$ICON_SRC" ]; then
  python3 << PYEOF
from PIL import Image
import os

src = "$ICON_SRC"
icon_dir = "$DEST/icons"
build_dir = "$DEST"

img = Image.open(src).convert("RGBA")

# Generate all icon sizes
for s in [32, 72, 96, 128, 144, 152, 192, 384, 512]:
    resized = img.resize((s, s), Image.LANCZOS)
    resized.save(os.path.join(icon_dir, "icon-{}x{}.png".format(s, s)))
    padded = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    inner = int(s * 0.8)
    offset = (s - inner) // 2
    inner_img = img.resize((inner, inner), Image.LANCZOS)
    padded.paste(inner_img, (offset, offset))
    padded.save(os.path.join(icon_dir, "icon-{}x{}-maskable.png".format(s, s)))

# favicon.ico
resized32 = img.resize((32, 32), Image.LANCZOS)
resized32.save(os.path.join(build_dir, "favicon.ico"), format="ICO")

print("Icons updated")
PYEOF

  # Patch index.html: add favicon.ico link and 32x32 icon
  sed -i '' 's|<link rel="icon" href="icons/icon-72x72.png"|<link rel="icon" href="favicon.ico" />\n  <link rel="icon" href="icons/icon-32x32.png" sizes="32x32" type="image/png" />\n  <link rel="icon" href="icons/icon-72x72.png"|' "$DEST/index.html"

  # Copy web-icon to build root
  cp "$ICON_SRC" "$DEST/web-icon.png"
fi

echo ""
echo "Web build ready at: $DEST"
echo "Deploy with:"
echo "  cd \"$DEST\""
echo "  firebase deploy --only hosting"
