#!/bin/sh
# bz_first.sh DIR: first start of a BizHawk version as the test user, to let it write its own config.ini; then sound off
export DISPLAY=:77 SDL_AUDIODRIVER=dummy
BH="$1"; rm -f "$BH/config.ini"; chmod -R a+rwX "$BH"
(cd "$BH" && runuser -u tester -- env DISPLAY=:77 SDL_AUDIODRIVER=dummy HOME=/home/tester LD_LIBRARY_PATH="$BH/dll:$BH:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled nohup mono EmuHawk.exe >/tmp/bh_first_out.txt 2>/tmp/bh_first_err.txt &)
for i in $(seq 1 60); do
  sleep 2
  W=$(xdotool search --onlyvisible --name "Initialization Error" | head -1)
  if [ -n "$W" ]; then xdotool windowactivate --sync $W; sleep 0.5; xdotool key Return; sleep 1; fi
  M=$(xdotool search --onlyvisible --name "^BizHawk" | head -1)
  if [ -n "$M" ]; then sleep 6; xdotool windowactivate --sync $M; sleep 0.5; xdotool key alt+F4; sleep 5; break; fi
done
pkill -x mono
ls -la "$BH/config.ini" && python3 - "$BH/config.ini" <<'PY'
import json, sys
j = json.load(open(sys.argv[1])); j['SoundEnabled'] = False
if 'SkipSuperuserPrivsCheck' in j: j['SkipSuperuserPrivsCheck'] = True
json.dump(j, open(sys.argv[1], 'w'), indent=2); print('config ok:', j.get('LastWrittenFrom'), 'sound', j['SoundEnabled'])
PY
