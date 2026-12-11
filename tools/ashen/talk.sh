#!/bin/bash
# talk.sh MAP X Y [extra go args] — walk next to X,Y, face it, press A and click through (advw: battles too)
H="$(dirname "$0")"
"$H/go.sh" "$1" "$2" "$3" adj "${@:4}" || exit $?
printf 'tap A 1\nwait 10\nadvw 2500\nwhere\n' | WAIT=170 "$H/run.sh" | grep -E "adv|where"
