#!/bin/bash
# usage: mix.sh <dir>  (vo_tight.wav + sfx.wav + music.wav -> mix.wav; voice -14 LUFS, true peak -1)
D=$1; cd $D
ffmpeg -y -loglevel error -i vo_tight.wav -af "highpass=f=80,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7" -ar 48000 -ac 1 voice.wav
ffmpeg -y -loglevel error -i sfx.wav -af loudnorm=I=-27:TP=-6 -ar 48000 sfx_n.wav
ffmpeg -y -loglevel error -i music.wav -af loudnorm=I=-27:TP=-6 -ar 48000 mus_n.wav
ffmpeg -y -loglevel error -i voice.wav -i sfx_n.wav -i mus_n.wav -filter_complex "[2][0]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=250[md];[0][1][md]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=0.89" -ar 48000 -ac 2 mix.wav
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
