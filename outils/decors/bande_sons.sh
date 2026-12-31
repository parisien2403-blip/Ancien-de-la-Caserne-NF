#!/bin/bash
# (10.660) La bande dans l'appartement C. bash bande_sons.sh <cri CC0 (scream-1.mp3, OpenGameArt)>  → public/sons/hante/enleve1-4.mp3, nous6.mp3
# enleve : le cri de chacun, à sa hauteur, qui s'éloigne dans l'appartement ; nous6 : « nous.mp3 » (voix fournie par la famille), dite à six voix, chacune sa hauteur et son retard.
set -e; D="$(cd "$(dirname "$0")/../../public/sons/hante" && pwd)"
# (10.662) enleve1-4 sont désormais faits par bande_cris.sh
ffmpeg -v error -y -i "$D/nous.mp3" -filter_complex "[0]aresample=44100,asplit=6[a][b][c][d][e][f];[a]anull[A];[b]rubberband=pitch=0.84,adelay=45[B];[c]rubberband=pitch=1.13,adelay=20[C];[d]rubberband=pitch=0.93,adelay=95[D];[e]rubberband=pitch=1.24,adelay=70[E];[f]rubberband=pitch=0.71,adelay=10[F];[A][B][C][D][E][F]amix=inputs=6:normalize=0:weights=1 .8 .75 .8 .55 .6,aecho=0.9:0.6:60|130:0.22|0.14,loudnorm=I=-15:TP=-1.5" -ac 1 -ar 44100 -b:a 96k "$D/nous6.mp3" </dev/null
