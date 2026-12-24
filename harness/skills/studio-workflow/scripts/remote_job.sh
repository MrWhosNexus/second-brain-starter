#!/usr/bin/env bash
# A job on another computer (Linux or macOS, over SSH) that finishes by itself when the connection drops.
#   remote_job.sh start   NAME USER@HOST FOLDER < commands.sh   sends FOLDER, starts the commands there, returns at once
#   remote_job.sh status  NAME USER@HOST                        running, done or stopped, and the last lines of its log
#   remote_job.sh collect NAME USER@HOST DEST                   brings finished files from the job's out folder to DEST
# The commands run inside the sent folder and must write results to "$OUT". Write scripts so that they skip finished files:
# then the same start command continues a job that was stopped. NAME: letters, digits, dashes.
# SSH_OPTS adds ssh options, MIN_FREE_GB (15) is the free room it wants there.
# exit: 0 fine, 2 other computer away (a started job goes on), 3 still running, 4 stopped early or failed, 1 wrong use
set -u; C=${1:-}; NAME=${2:-}; H=${3:-}; X=${4:-}; R="studio-jobs/$NAME"; MIN=${MIN_FREE_GB:-15}
use() { grep '^#' "$0" | tail -n +2 | cut -c3-; exit 1; }
[[ "$NAME" =~ ^[A-Za-z0-9-]+$ ]] || use
# The host must look like a host: a value starting with "-" would be read by ssh as an option.
[[ "$H" =~ ^([A-Za-z0-9_][A-Za-z0-9._-]*@)?[A-Za-z0-9][A-Za-z0-9.:_-]*$ ]] || use
far() { ssh ${SSH_OPTS:-} -o ConnectTimeout=10 -o BatchMode=yes -o ServerAliveInterval=15 -- "$H" "$@"; local r=$?; [ $r -eq 255 ] && { echo "AWAY: $H does not answer"; exit 2; }; return $r; }
case $C in
start)
  [ -d "$X" ] || use; CMDS="$(tr -d '\r')"; [ -n "$CMDS" ] || use
  far "mkdir -p ~/$R/work ~/$R/out && cd ~/$R && if [ -f pid ] && kill -0 \$(cat pid) 2>/dev/null; then echo 'already running'; exit 7; fi; g=\$(df -Pk . | awk 'END{print int(\$4/1048576)}'); [ \$g -ge $MIN ] || { echo \"only \$g GB free\"; exit 8; }" || { r=$?; [ $r -eq 7 ] && exit 0; exit 4; }
  tar cf - -C "$X" . | far "tar xf - -C ~/$R/work" || exit 4
  printf '%s\n' "$CMDS" | far "cat > ~/$R/commands.sh" || exit 4
  far "cd ~/$R && rm -f DONE && cat > run.sh && { nohup bash run.sh > job.log 2>&1 < /dev/null & echo \$! > pid; }; echo started" <<'RUN'
cd "$(dirname "$0")"; export OUT="$PWD/out"; cd work || exit 1
keep=(); command -v caffeinate > /dev/null && keep=(caffeinate -i)          # a Mac must not fall asleep over it
nice -n 10 ${keep[@]+"${keep[@]}"} bash -e ../commands.sh; echo "exit code $?" > ../DONE
RUN
  ;;
status)
  far "cd ~/$R 2>/dev/null || { echo 'no such job'; exit 1; }; echo \"files ready: \$(find out -type f | wc -l | tr -d ' ')\"; tail -n 4 job.log; if [ -f DONE ]; then echo \"DONE, \$(cat DONE)\"; grep -q 'code 0' DONE || exit 4; elif kill -0 \$(cat pid) 2>/dev/null; then echo RUNNING; exit 3; else echo 'STOPPED EARLY'; exit 4; fi" ;;
collect)
  [ -n "$X" ] || use; bash "$0" status "$NAME" "$H"; s=$?; [ $s -le 2 ] && [ $s -ne 0 ] && exit $s; mkdir -p "$X"
  far "cd ~/$R/out && COPYFILE_DISABLE=1 tar cf - ." | tar xf - -C "$X" || exit 4
  echo "in $X: $(find "$X" -type f | wc -l | tr -d ' ') files. The copy on the other computer is kept."; exit $s ;;
*) use ;;
esac
