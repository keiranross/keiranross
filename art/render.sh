#!/bin/sh
# PNG previews of assets/*.svg (to check by eye; not committed), with headless Chrome.
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
SRC=E:/Projects/keiranross-profile/assets
OUT=${1:-E:/Projects/keiranross-profile/art/preview}
mkdir -p "$OUT"
shot() { "$CH" --headless=new --disable-gpu --hide-scrollbars --default-background-color=00000000 --force-device-scale-factor=1 --window-size=$2,$3 --screenshot=$OUT/$1.png "file:///$SRC/$1.svg" >/dev/null 2>&1; }
shot banner 1600 460
shot card-lightbar 800 400
shot card-nofilter 800 400
shot card-viduty 1640 400
shot divider 1600 24
