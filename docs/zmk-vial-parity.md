# Vial and ZMK layout parity

`vial/corne-keymap.vil` is the source for the Piantor user keymap.
Run `python3 tools/sync-vial-zmk.py` after changing the export. Run the same
command with `--check` to detect drift without writing files.

The translation covers layers 0–8, all nine active combos, macro text and
the apostrophe tap dance. Layers 9–15 are unused transparent Vial slots.
The right home-row GUI modifier stays Right GUI. Both thumb layer-taps send
Space. The numeric layer retains Vial's angle brackets and disabled keys.
Combos activate on layers whose resolved keycodes match their Vial inputs.
The combo window is 100 ms; the tap-hold term is 300 ms. Quick tap and
prior-idle filtering are disabled. Home-row modifiers use balanced hold-tap
with opposite-hand triggers and thumb exceptions to approximate Vial's
permissive and chordal hold settings.

## Limits

- Piantor includes Corne's two outer Play/Pause keys.
- RGB is disabled. Vial's RGB toggle has no action.
- Piantor does not have the four encoders saved in the Vial export.
- QMK and ZMK have different event handling. The quote dance uses nested
  ZMK tap-dance/hold-tap behaviors for single quote, no single-hold action,
  paired apostrophes on double tap, and paired double quotes on double hold.
  Selection and hold timing need device verification; exact timing is not proven.
- Mouse movement, scrolling and buttons use the local `ilia,qmk-mouse`
  behavior rather than ZMK's speed-based mouse behaviors. Its report steps,
  initial delays, repeat intervals, acceleration, diagonal rounding and
  opposite-direction releases follow QMK's default accelerated mouse mode.
  The sync script also generates `zmk-piantor/src/vial_mouse_settings.h`
  from the export. Firmware-specific QMK overrides such as inertia or
  kinetic mode are not represented in a Vial export and are not assumed.
  USB/Bluetooth transport and host pointer settings can still affect feel.
- Board fallback keymaps remain upstream defaults. Builds must select the
  user config directory, as the existing build workflows do.

The sync removes previous ZMK-only bindings and combos, including Bluetooth
selection, reset shortcuts and delete-word combos, from the user keymaps.
It does not flash a keyboard or verify the current layout stored in Vial's
device EEPROM. Re-export Vial if that layout has changed.

## Device checks

Build and flash both halves using the board's config. Check Q+W for Escape,
Z+X for Tab, J+K+L for Enter, L+semicolon for Backspace, S+D+F for mouse,
both Spaces for layer 8, and both MO(1)/MO(2) thumbs for Caps Word.
On navigation, Down+Up sends Alt+Left; Up+Right sends Alt+Right.
Check both Space holds, same-hand rolls, opposite-hand modifiers, quote
single/double tap and hold, all three personal macros, and mouse scrolling.

## Mouse regression check

Download an unmodified `quantum/mousekey.c` from
[Vial QMK](https://github.com/vial-kb/vial-qmk/blob/vial/quantum/mousekey.c), then run
`python3 tools/test-qmk-mouse.py /path/to/mousekey.c`.
The test compiles both implementations with the saved settings and compares
over one million simulated millisecond reports. It covers initial movement,
both acceleration ramps, every direction, diagonals, mixed movement and
scrolling, opposite directions, clicks during movement, stopping, repeat
saturation and timer wrap. This tests report generation, not firmware
scheduling or USB/Bluetooth delivery on a physical keyboard.
