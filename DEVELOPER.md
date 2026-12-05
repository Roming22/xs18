# Developer guide

xs18 is a split-ish ultra-compact keyboard: Ergogen layout → KiCad PCB → RMK firmware for RP2040 (Seeed XIAO).

## Layout

```
board/ergogen/config/   Ergogen source (geometry, footprints, pins)
board/ergogen/output/   Generated PCBs, outlines, DXF previews
board/kicad/            Hand-finished KiCad project (routing, DRC, fab)
firmware/rmk/           RMK Rust firmware + keyboard.toml keymap
bin/                    Build entrypoints
.devcontainer/          Dev image (Fedora + Rust + npm tools)
```

## Setup

Everything runs in the project container. You need Docker (or Podman with a `docker` CLI).

**Option A — VS Code / Cursor Dev Container**

Open the repo in a Dev Container. On create it runs `tools/dependencies/install.sh` (ergogen, shellcheck, uv + DXF render deps).

**Option B — one-shot via `bin/build`**

From the host, `bin/build` builds image `xs18-dev` (Rust + uv) and re-runs itself inside the container. For ergogen and Python project deps, open the Dev Container once or run `tools/dependencies/install.sh` inside a container shell.

```bash
docker build -t xs18-dev -f .devcontainer/Dockerfile .
docker run --rm -it -v "$PWD:/workspace:Z" -w /workspace xs18-dev bash
# then:
./tools/dependencies/install.sh
```

Local (non-container) installs are possible but unsupported: Node (ergogen), uv/Python 3.13+, Rust stable with `thumbv6m-none-eabi`, `flip-link`, `cargo-binutils`, `cargo-hex-to-uf2`.

## Build commands

All commands go through `bin/build` (auto-wraps Docker if you're on the host):

```bash
./bin/build ergogen          # generate PCB/outlines + DXF PNGs
./bin/build kicad            # copy Ergogen .kicad_pcb into board/kicad/
./bin/build ergogen kicad    # both, in order
./bin/build firmware         # release UF2 → firmware/rmk/xs18.uf2 + images/keymap.svg
```

### Board workflow

1. Edit `board/ergogen/config/config.yaml`.
2. `./bin/build ergogen` → check `board/ergogen/output/`.
3. `./bin/build kicad` → refreshes the PCB file under `board/kicad/` (routing and other KiCad work stay there; re-copying overwrites the board file from Ergogen).
4. Finish in KiCad (nets, routing, fab exports under `board/kicad/production/`).

### Firmware workflow

1. Keymap / matrix: `firmware/rmk/keyboard.toml`.
2. App code: `firmware/rmk/src/`.
3. `./bin/build firmware` → `firmware/rmk/xs18.uf2` and regenerates `images/keymap.svg` (via keymap-drawer + `firmware/rmk/info.json`).

**Flash:** hold BOOT on the XIAO, plug USB, copy `xs18.uf2` onto the RP2040 mass-storage drive.

Vial unlock (from `keyboard.toml`): hold the four HRM Ctrl/Shift keys (D, R, N, L).

## Notes

- `:Z` on the volume mount is for SELinux (Fedora/RHEL hosts).
- `bin/build` lists available commands from `bin/*.sh`.
- KiCad itself is not in the container; open `board/kicad/kicad.kicad_pro` on the host.
