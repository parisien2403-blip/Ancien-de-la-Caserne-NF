#!/bin/bash
# (10.662) Vrais cris et souffles de la bande dans l'appartement C. bash bande_cris.sh <dossier des sources>  → public/sons/hante/enleve1-4, hoquet1-3, souffle1-3, etouffe1-3
# Sources, toutes CC0 : ahhh.mp3 (UncleSigmund, freesound, via Wikimedia Commons) ; scream-1, breath-1/2 (OpenGameArt) et gasp-1/2/3 (freesound) du paquet npm game-sound-effects ;
# human_02/04/06/07/08.ogg (80 CC0 creature SFX 2, rubberduck, OpenGameArt). Un cri par copain : 1 Daniel, 2 Éric, 3 Arnaud, 4 Laurent.
set -e; D="$(cd "$(dirname "$0")/../../public/sons/hante" && pwd)"; cd "$1"
F="aresample=44100,aformat=channel_layouts=mono"; S="-ac 1 -ar 44100 -b:a 80k"; I="ffmpeg -nostdin -v error -y"
# le cri part tout près, puis s'éloigne dans l'appartement et s'arrête net
loin(){ echo "asplit[u][v];[v]lowpass=f=850,aecho=0.8:0.7:70|140|230:0.5|0.35|0.22,afade=t=in:st=$1:d=0.6[w];[u]afade=t=out:st=$1:d=0.9[x];[x][w]amix=inputs=2:normalize=0,atrim=0:$2,afade=t=out:st=$(echo "$2-0.05" | bc):d=0.05,apad=pad_dur=0.25,loudnorm=I=-14:TP=-1.5:LRA=20"; }
cri(){ # sortie, sursaut, hauteur, cri, hauteur, retard, éloignement, coupure
 $I -i "$2" -i "$4" -filter_complex "[0]$F,rubberband=pitch=$3,apad=pad_dur=4[a];[1]$F,rubberband=pitch=$5,adelay=$6,apad=pad_dur=3[b];[a][b]amix=inputs=2:duration=shortest:normalize=0,$(loin $7 $8)" $S "$D/$1.mp3"; }
cri enleve1 human_07.ogg 1.05 ahhh.mp3 0.80 620 1.5 3.1
cri enleve2 human_02.ogg 1.12 ahhh.mp3 1.00 480 1.2 2.5
cri enleve3 human_04.ogg 0.95 ahhh.mp3 0.66 560 1.6 2.9
cri enleve4 gasp-2.mp3 1.15 scream-1.mp3 1.12 430 1.0 2.3
i=0; for q in "gasp-1 1.00" "gasp-2 0.95" "gasp-1 1.14"; do set -- $q; i=$((i+1)); $I -i $1.mp3 -af "$F,rubberband=pitch=$2,loudnorm=I=-18:TP=-2,apad=pad_dur=0.15" $S "$D/hoquet$i.mp3"; done
# souffle paniqué : de vraies inspirations et expirations, de plus en plus rapprochées
i=0; for p in 0.92 1.02 1.14; do i=$((i+1)); L=""; M=""; t=0; n=0; for d in 620 560 500 440 400 370 350; do if [ $((n%2)) = 0 ]; then s=0; v=0.55; else s=1; v=0.9; fi
 L="$L[$s:a]$F,atrim=0:0.5,rubberband=pitch=$(echo "$p*(1+0.03*($n%3))" | bc -l | cut -c1-5),volume=$v,adelay=$t[k$n];"; M="$M[k$n]"; t=$((t+d*7/10)); n=$((n+1)); done
 $I -i gasp-1.mp3 -i breath-2.mp3 -filter_complex "$L${M}amix=inputs=$n:normalize=0,highpass=f=140,loudnorm=I=-20:TP=-2:LRA=20" $S "$D/souffle$i.mp3"; done
# cri étouffé, quelque part derrière les murs
i=0; for q in "human_06.ogg 1.00 human_08.ogg 1.05" "human_08.ogg 1.12 human_02.ogg 0.96" "human_04.ogg 0.90 ahhh.mp3 0.78"; do set -- $q; i=$((i+1))
 $I -i $1 -i $3 -filter_complex "[0]$F,rubberband=pitch=$2,apad=pad_dur=3[a];[1]$F,rubberband=pitch=$4,atrim=0:1.4,afade=t=out:st=1.3:d=0.1,adelay=1150,apad=pad_dur=1.2[b];[a][b]amix=inputs=2:duration=shortest:normalize=0,lowpass=f=520,lowpass=f=700,aecho=0.8:0.75:85|190|310:0.5|0.35|0.2,atrim=0:3.6,afade=t=out:st=2.9:d=0.7,loudnorm=I=-19:TP=-2:LRA=20" $S "$D/etouffe$i.mp3"; done
