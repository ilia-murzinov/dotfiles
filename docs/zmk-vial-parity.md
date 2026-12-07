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
- Piantor currently tests the optional core `&mka` behavior from
  [ZMK PR #3582](https://github.com/zmkfirmware/zmk/pull/3582), pinned to
  an exact commit in both the manifest and build workflow. Buttons use
  the same core `&mka` instance to preserve movement while clicking.
  The sync script writes the ten mouse settings into the keymap.
  The core behavior is checked against source-free report traces of the
  previous private implementation. Its two time-to-max properties count
  repeats. Pointer and wheel ramp values remain 30 and 40 repeats.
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

The legacy local mouse implementation and its comparison test remain in
the repository for reference, but the hardware module no longer builds it.
The active core behavior has its own native simulator tests in the pinned
ZMK revision. The comparison below tests the legacy implementation only.

Download an unmodified `quantum/mousekey.c` from
[Vial QMK](https://github.com/vial-kb/vial-qmk/blob/vial/quantum/mousekey.c), then run
`python3 tools/test-qmk-mouse.py /path/to/mousekey.c`.
The test compiles both implementations with the saved settings and compares
over one million simulated millisecond reports. It covers initial movement,
both acceleration ramps, every direction, diagonals, mixed movement and
scrolling, opposite directions, clicks during movement, stopping, repeat
saturation and timer wrap. This tests report generation, not firmware
scheduling or USB/Bluetooth delivery on a physical keyboard.

## Test pin and rollback

The pinned core revision uses Zephyr 4.1. Piantor's board metadata and
build targets have been updated for that hardware model. GPIO assignments,
matrix transforms, and flash partitions are unchanged.

Roll back by reverting the complete pin commit, including the keymap,
workflow, and board compatibility changes. Changing the manifest alone
does not restore the previous board configuration.
