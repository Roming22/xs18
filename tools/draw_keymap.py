#!/usr/bin/env python3
"""Draw images/keymap.svg from firmware/rmk/keyboard.toml via keymap-drawer.

Adapts RMK's [[keymap.layer]] + [aliases] into the flatter [[layer]] form that
keymap-drawer's RMK parser expects, and keeps only 2-key combos for the diagram.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path


def expand_aliases(text: str, aliases: dict[str, str]) -> str:
    for name in sorted(aliases, key=len, reverse=True):
        text = text.replace(f"@{name}", aliases[name])
    return text


def lt_name_to_index(text: str, layer_names: list[str]) -> str:
    def repl(match: re.Match[str]) -> str:
        ref = match.group(1).strip()
        rest = match.group(2)
        if ref in layer_names:
            return f"LT({layer_names.index(ref)}{rest}"
        return match.group(0)

    return re.sub(r"LT\(([^,]+)(,.*?\))", repl, text)


def adapt_keyboard_toml(src: Path) -> str:
    data = tomllib.loads(src.read_text())
    aliases = data.get("aliases", {})
    layers = data.get("keymap", {}).get("layer", [])
    layer_names = [layer["name"] for layer in layers]

    out: list[str] = []
    for layer in layers:
        keys = expand_aliases(layer["keys"], aliases)
        keys = lt_name_to_index(keys, layer_names)
        out.append("[[layer]]")
        out.append(f'name = "{layer["name"]}"')
        out.append('keys = """')
        out.append(keys.strip())
        out.append('"""')
        out.append("")

    combos = data.get("behavior", {}).get("combo", {}).get("combos", [])
    out.append("[behavior.combo]")
    out.append("combos = [")
    for combo in combos:
        actions = combo.get("actions", [])
        if len(actions) != 2:
            continue
        actions = [lt_name_to_index(a, layer_names) for a in actions]
        output = lt_name_to_index(combo["output"], layer_names)
        acts = ", ".join(json.dumps(a) for a in actions)
        line = f"  {{ actions = [{acts}], output = {json.dumps(output)}"
        if "layer" in combo:
            line += f', layer = {combo["layer"]}'
        line += " },"
        out.append(line)
    out.append("]")
    out.append("")
    return "\n".join(out)


def draw_keymap(
    keyboard_toml: Path,
    info_json: Path,
    svg_out: Path,
    keymap_bin: str = "keymap",
) -> None:
    adapted = adapt_keyboard_toml(keyboard_toml)
    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".toml",
        prefix="xs18-keymap-",
        delete=False,
    ) as tmp:
        tmp.write(adapted)
        adapted_path = Path(tmp.name)

    try:
        parsed = subprocess.run(
            [keymap_bin, "parse", "-r", str(adapted_path)],
            check=True,
            capture_output=True,
            text=True,
        )
        drawn = subprocess.run(
            [keymap_bin, "draw", "-j", str(info_json), "-"],
            input=parsed.stdout,
            check=True,
            capture_output=True,
            text=True,
        )
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout or "").strip()
        raise SystemExit(
            f"keymap-drawer failed ({exc.returncode}): {detail or exc}"
        ) from exc
    finally:
        adapted_path.unlink(missing_ok=True)

    svg_out.parent.mkdir(parents=True, exist_ok=True)
    svg_out.write_text(drawn.stdout)
    print(f"Wrote {svg_out}")


def main() -> None:
    project_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--keyboard-toml",
        type=Path,
        default=project_dir / "firmware" / "rmk" / "keyboard.toml",
    )
    parser.add_argument(
        "--info-json",
        type=Path,
        default=project_dir / "firmware" / "rmk" / "info.json",
    )
    parser.add_argument(
        "--svg-out",
        type=Path,
        default=project_dir / "images" / "keymap.svg",
    )
    parser.add_argument(
        "--keymap-bin",
        default="keymap",
        help="keymap-drawer CLI (default: keymap on PATH)",
    )
    args = parser.parse_args()

    if not args.keyboard_toml.is_file():
        print(f"[ERROR] missing {args.keyboard_toml}", file=sys.stderr)
        raise SystemExit(1)
    if not args.info_json.is_file():
        print(f"[ERROR] missing {args.info_json}", file=sys.stderr)
        raise SystemExit(1)

    draw_keymap(args.keyboard_toml, args.info_json, args.svg_out, args.keymap_bin)


if __name__ == "__main__":
    main()
