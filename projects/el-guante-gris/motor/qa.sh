# bash qa.sh video h : mide y hace hojas de contacto
F=$1;h=$2;ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration -of csv=p=0 $F
ffmpeg -hide_banner -i $F -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^ +(I|Peak):"
ffmpeg -hide_banner -i $F -vf "scale=180:-1,blackdetect=d=.1:pix_th=.05,freezedetect=n=-55dB:d=.4" -an -f null - 2>&1 | grep -E "black_start|freeze_start"
ffmpeg -v error -y -i $F -vf "fps=1,scale=150:-1,tile=13x6" ../q${h}_%d.jpg;ls -la $F ${F%.mp4}-celular.mp4
