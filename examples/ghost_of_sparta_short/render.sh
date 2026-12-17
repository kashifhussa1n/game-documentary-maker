#!/bin/sh
# resumable: existing frames are skipped
cd "$(dirname "$0")"
PY=../../studio2d/.venv/Scripts/python.exe
for i in 0 1 2 3 4 5 6 7 8 9; do $PY scenes.py part $i 10 > r$i.log 2>&1 & done
wait
n=$(ls frames/*.jpg | wc -l)
echo "frames: $n"
[ "$n" -eq 3712 ] || { tail -n 4 r*.log; exit 1; }
ffmpeg -y -v error -framerate 60 -i frames/f%05d.jpg -i ../ghost_of_sparta/mix.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -af "volume=-2.2dB,alimiter=limit=0.70:attack=2:release=60:level=false" -c:a aac -b:a 192k -movflags +faststart ../../ghost_of_sparta_sonnet.mp4 || exit 1
ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration -show_entries format=duration,size -of compact ../../ghost_of_sparta_sonnet.mp4
