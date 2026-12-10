#!/bin/zsh
# 產生網頁用媒體：480p 影片、海報縮圖、影片封面、3D 機器頁複本
set -e
cd "${0:A:h}/../.."
for f in 成品/0*_預覽720p.mp4; do
  n=${${f:t}%%_*}   # 01..06
  ffmpeg -y -v error -i "$f" -vf "scale=854:480:flags=lanczos" -c:v libx264 -preset slow -crf 30 -maxrate 280k -bufsize 560k -pix_fmt yuv420p -c:a aac -b:a 64k -ac 2 -movflags +faststart "web/video/ep$n.mp4"
  ffmpeg -y -v error -ss 32 -i "$f" -frames:v 1 -vf "scale=854:480" -q:v 5 "web/img/ep${n}_cover.jpg"
done
for p in _series/posters/*.jpg; do n=${${p:t}%%_*}; sips -Z 1100 -s formatOptions 70 "$p" --out "web/img/ep${n}_poster.jpg" >/dev/null; done
cp 01_手搖發電機/machine/hand_crank_generator.html web/machine/ep01.html
cp 02_電磁感應小火車/machine/em_train.html web/machine/ep02.html
cp 03_冷次定律/machine/lenz_tube.html web/machine/ep03.html
cp 04_壓縮點火/machine/compression_igniter.html web/machine/ep04.html
cp 05_水管吸塵器/machine/hand_vacuum.html web/machine/ep05.html
cp 06_偏振片/machine/polarizer_bench.html web/machine/ep06.html
du -ch web/video web/img web/machine | tail -1
ls -la web/video
