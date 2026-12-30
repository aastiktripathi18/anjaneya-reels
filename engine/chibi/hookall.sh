cd /home/claude/anime/chibi; O=/home/claude/anjaneya-reels/out
for x in "$@"; do IFS=: read p o <<< "$x"; [ -f $O/orig/$o.mp4 ] || cp $O/$o.mp4 $O/orig/$o.mp4; python3 hook.py $p $O/orig/$o.mp4 /tmp/hk_$p.mp4 > /tmp/hk_$p.log 2>&1 && mv /tmp/hk_$p.mp4 $O/$o.mp4 && rm -f /tmp/hk_$p.raw && echo OK >> /tmp/hk_$p.log; done
