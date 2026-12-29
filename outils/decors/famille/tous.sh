# tous.sh <1 = refaire la tête> <cheveux> <tissu> <spp> [leger] : les quatre à la fois
cd /tmp/claude-0/s/405723431151/scratchpad/fam; for q in garcon1 garcon2 garcon3 fille4; do echo $q; done | xargs -P 4 -I{} sh -c "[ $1 = 1 ] && bash tete.sh {} >/dev/null 2>&1; bash fait.sh {} $2 $3 $4 $5" > f.out 2>&1; echo FINI >> f.out
