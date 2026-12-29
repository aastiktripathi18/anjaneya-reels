cd /home/claude/anime/chibi
for x in "$@"; do IFS=: read p o <<< "$x"; bash mk.sh $p $o > /tmp/mk_$p.log 2>&1; done
