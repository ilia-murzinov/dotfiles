#!/usr/bin/env python3
"""Translate the saved Corne Vial layout into the Piantor ZMK configuration."""

import argparse
import itertools
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ALIASES = dict(zip(
    'SCOLON SPACE GRV GRAVE TILD BSLS QUES MINUS PLUS SLASH ASTR EQUAL UNDS RBRC LBRC BSPACE PGUP PGDOWN LSHIFT LEFT RIGHT UP DOWN WH_L WH_R WH_U WH_D MS_L MS_R MS_U MS_D BTN1 BTN2 LGUI BRIU BRID MPLY MUTE VOLU VOLD EXLM AT HASH DLR PERC CIRC AMPR LPRN RPRN LABK RABK LCBR RCBR RBRACKET LBRACKET QUOTE ESCAPE ENTER'.split(),
    'SEMI SPACE GRAVE GRAVE TILDE BACKSLASH QUESTION MINUS PLUS SLASH ASTRK EQUAL UNDER RIGHT_BRACKET LEFT_BRACKET BSPC PAGE_UP PAGE_DOWN LEFT_SHIFT LEFT RIGHT UP DOWN SCRL_LEFT SCRL_RIGHT SCRL_UP SCRL_DOWN MOVE_LEFT MOVE_RIGHT MOVE_UP MOVE_DOWN MB1 MB2 LEFT_GUI C_BRIGHTNESS_INC C_BRIGHTNESS_DEC C_PLAY_PAUSE K_MUTE C_VOLUME_UP C_VOL_DN EXCL AT HASH DOLLAR PERCENT CARET AMPS LPAR RPAR LESS_THAN GREATER_THAN LEFT_BRACE RIGHT_BRACE RIGHT_BRACKET LEFT_BRACKET SQT ESCAPE RET'.split(), strict=True))
MODS = {'LSFT': 'LS', 'LCTL': 'LC', 'LALT': 'LA', 'LGUI': 'LG',
        'RGUI': 'RG', 'RALT': 'RA', 'RCTL': 'RC', 'RSFT': 'RS'}
HOLD = dict(zip(MODS, ['LEFT_SHIFT', 'LCTRL', 'LEFT_ALT', 'LEFT_GUI',
                       'RIGHT_GUI', 'RIGHT_ALT', 'RCTRL', 'RIGHT_SHIFT']))


def key(code):
    if code.startswith('KC_'):
        name = code[3:]
        return ALIASES.get(name, 'N' + name if name.isdigit() else name)
    name, inner = re.fullmatch(r'(\w+)\((.*)\)', code).groups()
    result = key(inner)
    for modifier in {'SGUI': ['LG', 'LS'], 'LCAG': ['LG', 'LA', 'LC'],
                     'LCG': ['LG', 'LC']}.get(name, [MODS.get(name, name)]):
        result = f'{modifier}({result})'
    return result


def binding(code):
    if code == 'KC_NO':
        return '&none'
    if code == 'KC_TRNS':
        return '&trans'
    if code == 'RGB_TOG':
        # Neither board enables RGB. This has no equivalent on these builds.
        return '&none'
    if code == 'TD(11)':
        return '&apos_td'
    if re.fullmatch(r'M\d+', code):
        return '&vial_macro_' + code[1:]
    if match := re.fullmatch(r'MO\((\d+)\)', code):
        return '&mo ' + match[1]
    if match := re.fullmatch(r'LT(\d+)\((.*)\)', code):
        return f'&lt {match[1]} {key(match[2])}'
    if match := re.fullmatch(r'(\w+)_T\((.*)\)', code):
        behavior = 'hml' if match[1].startswith('L') else 'hmr'
        return f'&{behavior} {HOLD[match[1]]} {key(match[2])}'
    if code.startswith('KC_WH_'):
        return '&qmk_mouse ' + str({'KC_WH_L': 4, 'KC_WH_R': 5, 'KC_WH_U': 6, 'KC_WH_D': 7}[code])
    if code.startswith('KC_MS_'):
        return '&qmk_mouse ' + str({'KC_MS_L': 0, 'KC_MS_R': 1, 'KC_MS_U': 2, 'KC_MS_D': 3}[code])
    if code.startswith('KC_BTN'):
        return '&qmk_mouse ' + str(7 + int(code[6:]))
    return '&kp ' + key(code)


def rows(layer, board):
    result = []
    for row in range(3):
        left, right = layer[row], layer[row + 4]
        middle = left[1:6] + right[5:0:-1]
        if board == 'piantor':
            result.append(([left[6]] if row < 2 else ['KC_NO']) + middle +
                          ([right[6]] if row < 2 else ['KC_NO']))
        else:
            result.append(middle if row < 2 else ['KC_NO'] + middle + ['KC_NO'])
    result.append(layer[3][3:6] + layer[7][5:2:-1])
    return result


def replace_section(text, name, body):
    start = re.search(r'    ' + name + r' \{', text).end()
    depth, end = 1, start
    while depth:
        depth += (text[end] == '{') - (text[end] == '}')
        end += 1
    return text[:start] + '\n' + body + '    ' + text[end - 1:]


def render(text, data, board):
    text = re.sub(r'#define ZMK_POINTING_DEFAULT_(?:MOVE|SCRL)_VAL \d+\n', '', text)
    text = re.sub(r'&(?:mmv|msc) \{.*?\n};\n\n', '', text, flags=re.S)
    text = text.lstrip('\n')
    if 'qmk_mouse: qmk_mouse' not in text:
        text += '''
/ {
    behaviors {
        qmk_mouse: qmk_mouse {
            compatible = "ilia,qmk-mouse";
            #binding-cells = <1>;
            display-name = "QMK mouse";
        };
    };
    qmk_mouse_listener {
        compatible = "zmk,input-listener";
        device = <&qmk_mouse>;
    };
};
'''
    layers = [rows(layer, board) for layer in data['layout'][:9]]
    flat = [sum(layer, []) for layer in layers]
    names = ['base', 'rus', 'nav', 'sym', 'lt4_stub', 'mouse', 'media', 'macros', 'sym_add']
    body = '        compatible = "zmk,keymap";\n\n'
    for name, layer in zip(names, layers):
        body += f'        {name} {{\n            bindings = <\n'
        body += ''.join('                ' + '  '.join(map(binding, row)) + '\n' for row in layer)
        body += '            >;\n        };\n\n'
    text = replace_section(text, 'keymap', body)
    body = '        compatible = "zmk,combos";\n\n'
    for index, combo in enumerate(data['combo']):
        inputs, output = [c for c in combo[:4] if c != 'KC_NO'], combo[4]
        if not inputs or output == 'KC_NO':
            continue
        groups = {}
        for layer_index, layer in enumerate(flat):
            effective = [next((flat[n][p] for n in range(layer_index, -1, -1)
                               if flat[n][p] != 'KC_TRNS'), 'KC_NO') for p in range(len(layer))]
            positions = [[p for p, code in enumerate(effective) if code == c] for c in inputs]
            for match in itertools.product(*positions):
                groups.setdefault(tuple(sorted(match)), []).append(layer_index)
        assert groups, f'Combo {index} has no matching keys'
        for variant, (positions, active) in enumerate(groups.items()):
            body += (f'        vial_combo_{index}_{variant} {{\n'
                     f'            bindings = <{binding(output) if output != "QK_CAPS_WORD_TOGGLE" else "&caps_word"}>;\n'
                     f'            key-positions = <{" ".join(map(str, positions))}>;\n'
                     f'            layers = <{" ".join(map(str, active))}>;\n'
                     f'            timeout-ms = <{data["settings"]["2"]}>;\n'
                     '        };\n\n')
    text = replace_section(text, 'combos', body)
    term = data['settings']['7']
    text = re.sub(r'require-prior-idle-ms = <\d+>;', 'require-prior-idle-ms = <0>;', text)
    text = re.sub(r'quick-tap-ms = <\d+>;', 'quick-tap-ms = <0>;', text)
    # Permissive + chordal hold: opposite-hand completed taps select hold.
    for name in ['hml', 'hmr']:
        text = re.sub(r'(' + name + r':.*?tapping-term-ms = <)\d+(>;)',
                      rf'\g<1>{term}\2', text, flags=re.S)
        if board == 'piantor':
            opposite = ([p for p in range(36) if p % 12 >= 6] if name == 'hml'
                        else [p for p in range(36) if p % 12 < 6])
            opposite += list(range(36, 42))
        else:
            opposite = (list(range(5, 10)) + list(range(15, 20)) + list(range(26, 32))
                        if name == 'hml' else
                        list(range(5)) + list(range(10, 15)) + list(range(20, 26)))
            opposite += list(range(32, 38))
        text = re.sub(r'(' + name + r':.*?hold-trigger-key-positions = )<[^;]+;',
                      r'\g<1><' + ' '.join(map(str, opposite)) + '>;', text, flags=re.S)
    text = re.sub(r'(&mt \{.*?tapping-term-ms = <)\d+(>;)', rf'\g<1>{term}\2', text, flags=re.S)
    if '&lt {' not in text:
        text = text.replace('/ {', f'&lt {{\n    flavor = "balanced";\n    tapping-term-ms = <{term}>;\n    quick-tap-ms = <0>;\n}};\n\n/ {{', 1)
    # Vial TD11: single tap quote, single hold nothing, double tap apostrophe
    # pair, double hold double-quote pair. ZMK composes dance and hold-tap.
    text = re.sub(r'(apos_td:.*?bindings = )<[^;]+;',
                  r'\1<&vial_quote_single 0 SQT>, <&vial_quote_double 0 0>;', text, flags=re.S)
    if 'vial_quote_single:' not in text:
        extra = ''
        for name, hold, tap in [('single', '&none', '&kp'),
                                 ('double', '&vial_macro_3', '&vial_macro_2')]:
            extra += f'''        vial_quote_{name}: vial_quote_{name} {{
            compatible = "zmk,behavior-hold-tap";
            #binding-cells = <2>;
            flavor = "tap-preferred";
            tapping-term-ms = <300>;
            bindings = <{hold}>, <{tap}>;
        }};

'''
        text = text.replace('    behaviors {\n', '    behaviors {\n' + extra, 1)
    text = re.sub(r'(vial_quote_single:.*?bindings = )<[^;]+;',
                  r'\1<&none>, <&kp>;', text, flags=re.S)
    text = re.sub(r'(vial_quote_double:.*?bindings = )<[^;]+;',
                  r'\1<&vial_macro_3>, <&vial_macro_2>;', text, flags=re.S)
    macros = ''
    for index, actions in enumerate(data['macro']):
        if not actions:
            continue
        keys = []
        for action, value in actions:
            if action == 'tap':
                keys.append('&kp ' + key(value))
            elif action == 'text':
                special = {'@': 'AT', '.': 'DOT', '(': 'LPAR', ')': 'RPAR',
                           '`': 'GRAVE', "'": 'SQT', '"': 'DOUBLE_QUOTES'}
                for char in value:
                    code = special.get(char, 'N' + char if char.isdigit() else
                                       f'LS({char})' if char.isupper() else char.upper())
                    keys.append('&kp ' + code)
            else:
                raise ValueError(f'Unsupported macro action: {action}')
        macros += f'''        vial_macro_{index}: vial_macro_{index} {{
            compatible = "zmk,behavior-macro";
            #binding-cells = <0>;
            wait-ms = <0>;
            tap-ms = <{data['settings']['18']}>;
            bindings = <{' '.join(keys)}>;
        }};

'''
    # Replace only generated macros; retain existing user definitions/comments.
    text = re.sub(r'        vial_macro_\d+:.*?\n        };\n\n', '', text, flags=re.S)
    text = text.replace('    macros {\n', '    macros {\n' + macros, 1)
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = json.loads((ROOT / 'vial/corne-keymap.vil').read_text())
    failed = False
    settings = data['settings']
    values = [settings[str(n)] for n in range(9, 18)]
    delay, interval, delta, speed, ramp, wheel_delay, wheel_interval, wheel_speed, wheel_ramp = values
    # QMK stores initial delays in 10 ms units, truncating remainders.
    header = ('/* Generated from vial/corne-keymap.vil by tools/sync-vial-zmk.py. */\n'
              f'static const struct qm_config qm_move_config = {{{delay // 10 * 10}, {interval}, {delta}, {speed}, {ramp}}};\n'
              f'static const struct qm_config qm_wheel_config = {{{wheel_delay // 10 * 10}, {wheel_interval}, 1, {wheel_speed}, {wheel_ramp}}};\n')
    target = ROOT / 'zmk-piantor/src/vial_mouse_settings.h'
    if args.check:
        failed |= target.read_text() != header
        print(f'{target.relative_to(ROOT)}: {"OK" if target.read_text() == header else "DRIFT"}')
    else:
        target.write_text(header)
    for board, path in [('piantor', 'zmk-piantor/config/piantor_pro_bt.keymap')]:
        target = ROOT / path
        before = target.read_text()
        after = render(before, data, board)
        assert render(after, data, board) == after, 'Generation must be idempotent'
        if args.check:
            print(f'{path}: {"OK" if before == after else "DRIFT"}')
            failed |= before != after
        else:
            target.write_text(after)
            print(f'{path}: synced 9 layers and 9 combos')
    raise SystemExit(int(failed))


if __name__ == '__main__':
    main()
