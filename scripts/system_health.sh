#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
LOG_FILE="$PROJECT_DIR/health_log.txt"

MODE="text"
if [[ "${1:-}" == "--json" ]]; then
    MODE="json"
elif [[ $# -gt 0 ]]; then
    echo "Usage: $0 [--json]"
    exit 1
fi

TIMESTAMP="$(date -Is)"
CPU_USAGE="$(top -bn1 | awk -F'[, ]+' '/Cpu\(s\)/ {for(i=1;i<=NF;i++) if($i=="id"){printf "%.1f",100-$(i-1); exit}}')"
CPU_USAGE="${CPU_USAGE:-N/A}"
MEMORY_USAGE="$(free -b | awk '/^Mem:/ {printf "%.1f%% (%s bytes used / %s bytes total)", ($3/$2)*100, $3, $2}')"
DISK_USAGE="$(df -hT)"
LOAD_AVERAGE="$(awk '{print $1, $2, $3}' /proc/loadavg)"
TOP_PROCESSES="$(ps -eo pid,comm,%mem,%cpu --sort=-%mem | head -n 6)"

if [[ "$MODE" == "json" ]]; then
    export REPORT_TIMESTAMP="$TIMESTAMP"
    export REPORT_CPU="$CPU_USAGE"
    export REPORT_MEMORY="$MEMORY_USAGE"
    export REPORT_DISK="$DISK_USAGE"
    export REPORT_LOAD="$LOAD_AVERAGE"
    export REPORT_PROCESSES="$TOP_PROCESSES"

    OUTPUT="$(python3 -c '
import json
import os

print(json.dumps({
    "timestamp": os.environ["REPORT_TIMESTAMP"],
    "cpu_usage_percent": os.environ["REPORT_CPU"],
    "memory_usage": os.environ["REPORT_MEMORY"],
    "disk_usage": os.environ["REPORT_DISK"],
    "load_average": os.environ["REPORT_LOAD"],
    "top_5_processes": os.environ["REPORT_PROCESSES"]
}, indent=2))
')"
else
    OUTPUT="$(printf 'System Health Report\nTimestamp: %s\nCPU Usage: %s%%\nMemory: %s\nLoad Average: %s\n\nDisk Usage:\n%s\n\nTop 5 Memory Processes:\n%s' \
        "$TIMESTAMP" "$CPU_USAGE" "$MEMORY_USAGE" "$LOAD_AVERAGE" "$DISK_USAGE" "$TOP_PROCESSES")"
fi

printf '%s\n' "$OUTPUT" | tee -a "$LOG_FILE"