#!/usr/bin/env python3
"""Compare Piantor mouse reports with an unmodified Vial QMK mousekey.c.

Usage: python3 tools/test-qmk-mouse.py /path/to/quantum/mousekey.c
Requires clang. Downloads are deliberately separate from this test.
"""
import ctypes
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


class Report(ctypes.Structure):
    _fields_ = [(name, ctypes.c_int8) for name in ('x', 'y', 'h', 'v', 'buttons')]


def main():
    source = Path(sys.argv[1]).read_text()
    settings = json.loads((ROOT / 'vial/corne-keymap.vil').read_text())['settings']
    names = ['MOUSEKEY_DELAY', 'MOUSEKEY_INTERVAL', 'QS_mousekey_move_delta',
             'MOUSEKEY_MAX_SPEED', 'MOUSEKEY_TIME_TO_MAX', 'MOUSEKEY_WHEEL_DELAY',
             'MOUSEKEY_WHEEL_INTERVAL', 'MOUSEKEY_WHEEL_MAX_SPEED', 'MOUSEKEY_WHEEL_TIME_TO_MAX']
    defines = '\n'.join(f'#define {name} {settings[str(i)]}' for i, name in enumerate(names, 9))
    common = '''
#include <stdbool.h>
#include <stdint.h>
#include <string.h>
typedef struct { int8_t x,y,h,v,buttons; } report_mouse_t;
static report_mouse_t captured;
static uint16_t now;
static uint16_t timer_read(void) { return now; }
static uint16_t timer_elapsed(uint16_t since) { return now - since; }
static void host_mouse_send(report_mouse_t *report) { captured = *report; }
static bool has_mouse_report_changed(report_mouse_t *a, report_mouse_t *b) {
    return memcmp(a,b,sizeof(*a)) != 0;
}
static bool debug_mouse = false;
#define print(...) ((void)0)
#define print_hex8(...) ((void)0)
#define print_decs(...) ((void)0)
#define print_dec(...) ((void)0)
#define MOUSEKEY_MOVE_MAX 127
#define MOUSEKEY_WHEEL_MAX 127
#define MOUSEKEY_WHEEL_DELTA 1
#define IS_MOUSEKEY_BUTTON(c) ((c) >= 8 && (c) <= 9)
enum { QK_MOUSE_CURSOR_LEFT, QK_MOUSE_CURSOR_RIGHT, QK_MOUSE_CURSOR_UP,
QK_MOUSE_CURSOR_DOWN, QK_MOUSE_WHEEL_LEFT, QK_MOUSE_WHEEL_RIGHT,
QK_MOUSE_WHEEL_UP, QK_MOUSE_WHEEL_DOWN, QK_MOUSE_BUTTON_1, QK_MOUSE_BUTTON_2,
QK_MOUSE_ACCELERATION_0, QK_MOUSE_ACCELERATION_1, QK_MOUSE_ACCELERATION_2 };
void mousekey_send(void);
bool should_mousekey_report_send(report_mouse_t *report);
'''
    with tempfile.TemporaryDirectory(prefix='piantor-mouse-test-') as directory:
        work = Path(directory)
        for header in ['keycode.h', 'host.h', 'timer.h', 'print.h', 'debug.h',
                       'mousekey.h', 'qmk_settings.h']:
            (work / header).write_text('')
        (work / 'reference.c').write_text(common + defines + '\n' + source + '''
report_mouse_t event(unsigned code, bool pressed, uint16_t time) {
    now = time;
    if (pressed) mousekey_on(code); else mousekey_off(code);
    mousekey_send();
    return captured;
}
report_mouse_t tick(uint16_t time) {
    now = time;
    captured = (report_mouse_t){0};
    mousekey_task();
    return captured;
}
void reset(void) { mousekey_clear(); last_timer_c = last_timer_w = 0; }
''')
        (work / 'candidate.c').write_text('''
#include "qmk_mouse.h"
static struct qm_state state;
struct qm_report event(unsigned code, bool pressed, uint16_t time) {
    return qm_key(&state, code, pressed, time);
}
struct qm_report tick(uint16_t time) { return qm_tick(&state, time); }
void reset(void) { state = (struct qm_state){0}; }
''')
        libraries = []
        for name in ['reference', 'candidate']:
            output = work / (name + '.dylib')
            subprocess.run(['clang', '-std=c11', '-Wall', '-Wextra', '-Wno-unused-function',
                            '-Wno-unused-variable', '-shared', '-fPIC',
                            '-fsanitize=undefined', '-I', str(ROOT / 'zmk-piantor/src'),
                            str(work / (name + '.c')), '-o', str(output)], check=True)
            library = ctypes.CDLL(str(output))
            library.event.argtypes = [ctypes.c_uint, ctypes.c_bool, ctypes.c_uint16]
            library.tick.argtypes = [ctypes.c_uint16]
            library.event.restype = library.tick.restype = Report
            libraries.append(library)

        def compare(operation, *args):
            reports = [getattr(library, operation)(*args) for library in libraries]
            # Zero-motion reports can be suppressed by ZMK. Button states are
            # checked on key events; QMK suppresses some unchanged idle reports.
            fields = ('x', 'y', 'h', 'v', 'buttons') if operation == 'event' else ('x', 'y', 'h', 'v')
            values = [tuple(getattr(report, f) for f in fields) for report in reports]
            assert values[0] == values[1], (operation, args, values)

        count = 0
        # Long independent and diagonal holds exercise both ramps, repeat
        # saturation, initial steps, and the 16-bit millisecond timer wrap.
        for codes in [(0,), (1,), (2,), (3,), (4,), (5,), (6,), (7,),
                      (0, 2), (1, 3), (4, 6), (5, 7), (0, 6)]:
            for library in libraries:
                library.reset()
            for code in codes:
                compare('event', code, True, 0)
            for time in range(1, 70000):
                compare('tick', time & 65535)
                count += 1
            for code in codes:
                compare('event', code, False, 4464)
            compare('tick', 4465)
        # Chords, direction reversals, button presses while moving, and
        # releases of losing opposite directions.
        randomizer = random.Random(42)
        for library in libraries:
            library.reset()
        held = set()
        for time in range(100000):
            if randomizer.randrange(7) == 0:
                code = randomizer.randrange(10)
                pressed = code not in held
                compare('event', code, pressed, time & 65535)
                held.symmetric_difference_update({code})
            compare('tick', time & 65535)
            count += 1
        print(f'PASS: {count:,} millisecond trace comparisons against Vial QMK mousekey.c')


if __name__ == '__main__':
    main()
