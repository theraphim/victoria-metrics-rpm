#!/bin/sh
# Usage: start <data dir> <command...>
# Stops the server from accepting data once less than MIN_FREE_PERCENT
# of the filesystem holding <data dir> is free.
set -eu
dir=$1
shift
fs=$(stat -f -c '%b %S' "$dir")
min=$(( ${fs% *} * ${fs#* } / 100 * ${MIN_FREE_PERCENT:-20} ))
exec "$@" -storage.minFreeDiskSpaceBytes="$min"
