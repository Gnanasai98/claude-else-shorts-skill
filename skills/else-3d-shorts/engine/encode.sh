#!/bin/bash
# usage: encode.sh <project>   fr/ + audio/mix.wav -> youtube-1440p.mp4 and instagram-1080p.mp4 (Instagram refuses files over 100 MB)
set -e; P=$1; N=$(ls "$P/fr" | wc -l); D=$(python3 -c "print($N/30)")
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t $D -movflags +faststart"
ffmpeg -y -v error -framerate 30 -i "$P/fr/f%05d.jpg" -i "$P/audio/mix.wav" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[b]scale=1080:1920:flags=lanczos[c]" \
 -map "[a]" -map 1:a -c:v libx264 -preset faster -crf 17 $C "$P/youtube-1440p.mp4" -map "[c]" -map 1:a -c:v libx264 -preset faster -crf 18 $C "$P/instagram-1080p.mp4"
for f in youtube-1440p instagram-1080p; do ffprobe -v error -select_streams v -show_entries stream=width,height,nb_frames:format=duration,size -of compact "$P/$f.mp4"; done
S=$(stat -c %s "$P/instagram-1080p.mp4"); [ "$S" -lt 104857600 ] || echo "WARNING: instagram-1080p.mp4 is over 100 MB; raise its crf"
