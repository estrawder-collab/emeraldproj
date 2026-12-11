#!/bin/bash
# from a hall's bottom: walk up into the elite's room, fight, walk to the far door
H="$(dirname "$0")"
printf 'walk U10\nwait 150\nadv 200\nwalk U1\nwait 16\npress Up 3\nwait 16\ntap A 1\nwait 10\nadvw 3000\nwhere\nheal\nuntilfree 30\nwalk R1,U2,L1,U2\nwait 150\nwhere\n' | WAIT=175 "$H/run.sh" | grep -E "adv|where|walk"
