# bash unir.sh salida.mp4 : une seg/*.mp4 con a/mix$H.wav a -14 LUFS y hace la copia para celular
F="$1"; H="$2"; for f in seg$H/???.mp4; do echo "file '$f'"; done > l$H.txt
J=$(ffmpeg -hide_banner -i a/mix$H.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -f concat -safe 0 -i l$H.txt -i a/mix$H.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000,alimiter=limit=${LIM:-0.79}:level=false:attack=2:release=60" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$F"
ffmpeg -v error -y -i "$F" -c:v libx264 -preset veryfast -crf 23 -maxrate 3500k -bufsize 7M -c:a copy -movflags +faststart "${F%.mp4}-celular.mp4"
