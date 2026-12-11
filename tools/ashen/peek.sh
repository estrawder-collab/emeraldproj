#!/bin/bash
# peek.sh MAP X Y TAG N [go args] — walk next to X,Y, talk, screenshot the next N text boxes (TAG1..TAGN), then decline with B and finish
H="$(dirname "$0")"
"$H/go.sh" "$1" "$2" "$3" adj "${@:6}" >/dev/null || { echo "peek: go failed"; exit 1; }
{ printf 'tap A 1\nwait 24\nshot %s0\n' "$4"; for i in $(seq 1 "$5"); do printf 'tap A 1\nwait 24\nshot %s%s\n' "$4" "$i"; done; printf 'tap B 2\nwait 10\nadv 100\nwhere\n'; } | WAIT=90 "$H/run.sh" | grep -E "where|adv"
