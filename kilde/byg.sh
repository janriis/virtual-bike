#!/usr/bin/env bash
# Bygger hele rundturen og lægger den som index.html i roden af repoet.
set -euo pipefail
cd "$(dirname "$0")"
python3 prep.py                 # midtbyen: huse, veje, træer
python3 prep2.py                # facader, butikker, skilte
python3 facade.py atlas         # butiksvinduer (facader, overflader og træer ligger færdige i materialer/)
python3 build.py                # 3D-model af midtbyen i Blender (bpy)
python3 export_web.py
python3 prep_by.py              # resten af byen
python3 -c "from PIL import Image; Image.open('tex_land.png').convert('RGB').quantize(128, method=Image.Quantize.MAXCOVERAGE, kmeans=4, dither=Image.Dither.NONE).save('tex_land.png')"
python3 prep_net.py             # vejnet og parkerede biler
python3 prep_adr.py             # husnumre til ruten
python3 prep_sted.py            # steder til ruten: butikker, hospital, station ...
[ -d web/node_modules ] || (cd web && npm ci)
python3 web/build_web.py
cp out/Rundtur-Torvet.html ../index.html
