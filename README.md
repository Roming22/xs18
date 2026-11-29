# xs18

Ultra-compact ergonomic keyboard, originally inspired by the [Piano Keyboard](https://www.pcbway.com/project/shareproject/18_Key_Keyboard_The_Piano_2_afbac38f.html).

## Why?

I never learned to touch-type, and was never that fast. I made lots of typos and had to look at the keyboard just to put my hands back after stretching to a far-away key.

An ergo columnar board didn't help much.

Then I found Ben's videos on compact keyboards. No hand movement, almost no finger movement, pinky as an anchor — that clicked. I started working on my own keymap, aiming for something easy to memorize.

## FAQ

### What's the logic behind the keymap?

- Home row first, then top row, then pinkies, then 2-finger combos, then layers where the same order of priority loosely applies.
- Most-used letters: single short press.
- Less-used letters: combos (eg `S+A` → `F`, `S+E` → `B`).
- Clipboard cluster: `C` in the middle for Copy; `X` combo left for Cut (caret moves back); `V` combo right for Paste (caret moves forward); `Z` as a bridge combo for Undo.
- `U` and `Y` count as vowels, so they are combos of the home-row vowels.
- Hold top-row keys for Shift, Alt, and Control.
- Hold some home-row / thumb keys for layers.
- Symbol layer uses symmetry (`\` / `/`, brackets) and memorable shifts (`.` → `:`, `,` → `;`, `-` → `+`, `/` → `*`).
- System layer: key position roughly matches caret movement.

![Keymap](images/keymap.svg)

### Why xs18?

Extra-small, 18-key: the core of the keymap that covers the full US-English layout (i.e. the xs20 without the top row pinkies).

The board itself has 20 keys and is called xs20. The extras keys come free (20 is the same pin count as 18) and may be helpful in the future (e.g. accented letters, macos `globe` key, etc).

### Can you actually get any work done on such a keyboard?
Yes. I've used some version of the 18-key keymap on a slightly larger board stripped of unnecessary keys as a daily driver since end of Summer 2025. I'm typing fast enough that it isn't an issue, and I no longer need to look at the keyboard.

## Credits

- [Ben Vallack](https://github.com/benvallack) for the original idea: [Building the ultimate portable keyboard ](https://www.youtube.com/watch?v=c18vkHG_7tY) (10 min. 2023-01-12).
- [Will Puckett](https://github.com/willpuckett) for the [Sessile](https://github.com/willpuckett/sessile-template) used as a proof of concept.
- [Ergogen](https://ergogen.xyz) for the PCB layout.
- [RMK](https://rmk.rs) for the firmware.
