#!/bin/bash
# go.sh MAP TX TY [adj] [surf] [x,y ...] — walk there, fighting/clearing whatever interrupts; faces the target with adj.
H="$(dirname "$0")"
MAP=$1; TX=$2; TY=$3; shift 3
EXTRA=("$@"); BLK=()
for i in $(seq 1 14); do
  W=$(printf 'where\n' | WAIT=20 "$H/run.sh" | grep '^where')
  read -r _ CM CX CY FREE INB <<< "$W"
  if [ "$INB" = "true" ] || [ "$FREE" = "false" ]; then printf 'advw 1500\n' | WAIT=160 "$H/run.sh" | grep adv; continue; fi
  if [ "$CM" != "$MAP" ]; then echo "go: on $CM $CX,$CY (wanted $MAP)"; exit 2; fi
  P=$(python3 "$H/walkpath.py" "$MAP" "$CX" "$CY" "$TX" "$TY" "${EXTRA[@]}" "${BLK[@]}" 2>&1) || { echo "go: $P from $CX,$CY"; exit 3; }
  if [ "$P" = "walk U0" ]; then echo "go: there $CX,$CY"; exit 0; fi
  R=$(printf '%s\n' "$P" | WAIT=160 "$H/run.sh" | grep '^walk')
  echo "$P -> $R"
  case "$R" in
    *"walk done"*)
      F=${P##* F}; if [ "$F" != "$P" ]; then
        case $F in U) K=Up;; D) K=Down;; L) K=Left;; R) K=Right;; esac
        printf 'wait 16\npress %s 3\nwait 16\npress %s 3\nwait 8\n' $K $K | WAIT=30 "$H/run.sh" >/dev/null
      fi
      [ "${P%% F*}" = "$P" ] && { echo "go: arrived"; exit 0; }
      echo "go: arrived, facing $F"; exit 0;;
    *script*) printf 'advw 1500\n' | WAIT=160 "$H/run.sh" | grep adv;;
    *blocked*)
      read -r SX SY SEG <<< "$(echo "$R" | sed -E 's/walk stopped at ([0-9]+),([0-9]+) \(([UDLR])[0-9]+\).*/\1 \2 \3/')"
      case $SEG in U) BX=$SX; BY=$((SY-1));; D) BX=$SX; BY=$((SY+1));; L) BX=$((SX-1)); BY=$SY;; R) BX=$((SX+1)); BY=$SY;; esac
      BLK+=("$BX,$BY");;
  esac
done
echo "go: gave up"; exit 4
