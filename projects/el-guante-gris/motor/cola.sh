# espera los renders en curso y sigue con las historias pedidas
while pgrep -f "render.js 1080" >/dev/null; do sleep 5; done
for h in "$@"; do for v in 1 2; do for k in 0 1 2; do CRF=16 H=$h node render.js 1080 $k 3 > r${h}_$k.log 2>&1 & done; wait; done; echo "lista $h $(date +%T)" >> cola.log; done
