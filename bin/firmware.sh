#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

[ -n "${DEBUG:-}" ] && set -x
SCRIPT_DIR="$(
    cd "$(dirname "$0")" >/dev/null
    pwd
)"

usage() {
    echo "Usage:
    ${0##*/} [options]

Optional arguments:
    -d, --debug
        Activate tracing/debug mode.
    -h, --help
        Display this message.

Example:
    ${0##*/}
" >&2
}

parse_args() {
    while [[ $# -gt 0 ]]; do
        case $1 in
        -d | --debug)
            set -x
            DEBUG="--debug"
            export DEBUG
            ;;
        -h | --help)
            usage
            exit 0
            ;;
        *)
            usage
            echo "[ERROR] Unknown argument: $1"
            exit 1
            ;;
        esac
        shift
    done
}

init() {
    PROJECT_DIR="$(
        cd "$(dirname "$SCRIPT_DIR")" >/dev/null
        pwd
    )"
    FIRMWARE_DIR="$PROJECT_DIR/firmware/rmk"
    PYTHON_DIR="$PROJECT_DIR/tools/dependencies/python"
}

h1() {
    echo "
################################################################################
# $*
################################################################################
"
}

build_rmk() {
    h1 "Building RMK firmware"

    cd "$FIRMWARE_DIR"
    local hex="$FIRMWARE_DIR/target/xs18.hex"
    local uf2="$FIRMWARE_DIR/xs18.uf2"

    cargo build --release
    mkdir -p "$FIRMWARE_DIR/target"
    cargo objcopy --release -- -O ihex "$hex"
    cargo hex-to-uf2 \
        --input-path "$hex" \
        --output-path "$uf2" \
        --family rp2040
    rm -f "$hex"
    echo "Wrote $uf2"
}

draw_keymap() {
    h1 "Drawing keymap.svg"

    cd "$PYTHON_DIR"
    uv run python "$PROJECT_DIR/tools/draw_keymap.py"
    cd - >/dev/null
}

action() {
    build_rmk
    draw_keymap
}

main() {
    parse_args "$@"
    init
    action
}

if [ "${BASH_SOURCE[0]}" == "$0" ]; then
    main "$@"
fi
