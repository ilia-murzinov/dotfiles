/*
 * Exported from Keebart Studio
 * Keyboard: My Corne (Corne Choc Pro)
 * Layout: 5-column compact
 * Suggested config.h: #define COMBO_TERM 50
 * Note: Per-key tap/hold timing (tapping term, permissive hold, chordal hold, quick tap) should be configured in config.h.
 * Note: Per-key lighting, layer animations, and lock indicators are Studio-specific and are not included in keymap exports.
 */

#include QMK_KEYBOARD_H

enum layers {
    LAYER_BASE,
    LAYER_SYMBOLS,
    LAYER_NAVIGATION,
    LAYER_SYSTEM,
    LAYER_4,
    LAYER_5,
    LAYER_6,
    LAYER_7,
    LAYER_8
};

enum custom_keycodes {
    MC_4 = SAFE_RANGE,
    MC_5,
    MC_6
};

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [LAYER_BASE] = LAYOUT_split_3x5_3_ex2(
        KC_Q,      KC_W,      KC_E,      KC_R,      KC_T,      XXXXXXX,     KC_MPLY,   KC_Y,      KC_U,      KC_I,      KC_O,      KC_P,
        LSFT_T(KC_A), LCTL_T(KC_S), LALT_T(KC_D), LGUI_T(KC_F), KC_G,      XXXXXXX,     KC_MPLY,   KC_H,      RGUI_T(KC_J), RALT_T(KC_K), RCTL_T(KC_L), RSFT_T(KC_SCLN),
        KC_Z,      KC_X,      KC_C,      KC_V,      KC_B,        KC_N,      KC_M,      KC_COMM,   KC_DOT,    KC_QUOT,
                        MO(LAYER_7), MO(LAYER_NAVIGATION), LT(LAYER_4, KC_SPC),   LT(LAYER_SYSTEM, KC_SPC), MO(LAYER_SYMBOLS), MO(LAYER_6)
    ),
    [LAYER_SYMBOLS] = LAYOUT_split_3x5_3_ex2(
        _______,   _______,   _______,   _______,   KC_AMPR,   _______,     _______,   _______,   _______,   _______,   _______,   _______,
        KC_AT,     KC_CIRC,   _______,   _______,   _______,   _______,     _______,   _______,   _______,   _______,   _______,   _______,
        KC_RBRC,   KC_LBRC,   KC_QUES,   KC_SLSH,   _______,     _______,   _______,   _______,   _______,   _______,
                        _______,   _______,   _______,     _______,   _______,   _______
    ),
    [LAYER_NAVIGATION] = LAYOUT_split_3x5_3_ex2(
        LGUI(KC_1), LGUI(KC_2), LGUI(KC_3), LGUI(KC_4), LGUI(KC_5), XXXXXXX,     XXXXXXX,   XXXXXXX,   KC_PGDN,   KC_PGUP,   XXXXXXX,   XXXXXXX,
        KC_LSFT,   LCTL(KC_UP), LCTL(KC_LEFT), LCTL(KC_RGHT), XXXXXXX,   XXXXXXX,     XXXXXXX,   KC_LEFT,   KC_DOWN,   KC_UP,     KC_RGHT,   KC_BSPC,
        XXXXXXX,   XXXXXXX,   LSFT(LGUI(KC_LBRC)), LSFT(LGUI(KC_RBRC)), XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,
                        XXXXXXX,   XXXXXXX,   XXXXXXX,     LGUI(KC_SPC), XXXXXXX,   XXXXXXX
    ),
    [LAYER_SYSTEM] = LAYOUT_split_3x5_3_ex2(
        KC_GRV,    KC_TILD,   KC_BSLS,   KC_PIPE,   KC_QUES,   _______,     _______,   _______,   _______,   _______,   _______,   _______,
        KC_MINS,   KC_PLUS,   KC_SLSH,   KC_ASTR,   KC_EQL,    _______,     _______,   _______,   KC_LBRC,   KC_RBRC,   _______,   _______,
        KC_UNDS,   _______,   _______,   _______,   _______,     _______,   _______,   _______,   _______,   _______,
                        _______,   _______,   MO(LAYER_8),   _______,   _______,   _______
    ),
    [LAYER_4] = LAYOUT_split_3x5_3_ex2(
        _______,   _______,   _______,   _______,   _______,   _______,     _______,   _______,   _______,   _______,   _______,   _______,
        _______,   _______,   _______,   _______,   _______,   _______,     _______,   _______,   _______,   _______,   _______,   _______,
        _______,   _______,   _______,   _______,   _______,     _______,   _______,   _______,   _______,   KC_SLSH,
                        _______,   _______,   _______,     MO(LAYER_8), _______,   _______
    ),
    [LAYER_5] = LAYOUT_split_3x5_3_ex2(
        XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   MS_WHLR,   MS_WHLU,   MS_WHLD,   MS_WHLL,   XXXXXXX,
        KC_LSFT,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   MS_LEFT,   MS_DOWN,   MS_UP,     MS_RGHT,   XXXXXXX,
        XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   LSFT(LGUI(KC_LBRC)), LSFT(LGUI(KC_RBRC)), XXXXXXX,   XXXXXXX,
                        _______,   _______,   KC_LGUI,     MS_BTN1,   MS_BTN2,   XXXXXXX
    ),
    [LAYER_6] = LAYOUT_split_3x5_3_ex2(
        XXXXXXX,   XXXXXXX,   LSFT(LGUI(KC_3)), LSFT(LGUI(KC_4)), XXXXXXX,   RGB_TOG,     XXXXXXX,   XXXXXXX,   KC_BRID,   KC_BRIU,   XXXXXXX,   XXXXXXX,
        LCTL(LALT(LGUI(KC_LEFT))), LCTL(LALT(LGUI(KC_F))), LCTL(LGUI(KC_F)), LCTL(LALT(LGUI(KC_RGHT))), XXXXXXX,   XXXXXXX,     XXXXXXX,   KC_MPLY,   KC_VOLD,   KC_VOLU,   KC_MUTE,   XXXXXXX,
        XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,
                        XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX
    ),
    [LAYER_7] = LAYOUT_split_3x5_3_ex2(
        XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,
        XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   MC_6,      MC_5,      MC_4,      XXXXXXX,
        XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,   XXXXXXX,
                        XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX
    ),
    [LAYER_8] = LAYOUT_split_3x5_3_ex2(
        KC_1,      KC_2,      KC_3,      KC_4,      KC_5,      XXXXXXX,     XXXXXXX,   KC_6,      KC_7,      KC_8,      KC_9,      KC_0,
        KC_EXLM,   KC_AT,     KC_HASH,   KC_DLR,    KC_PERC,   XXXXXXX,     XXXXXXX,   KC_CIRC,   KC_AMPR,   KC_ASTR,   KC_LPRN,   KC_RPRN,
        KC_LT,     KC_LBRC,   KC_LCBR,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   KC_RCBR,   KC_RBRC,   KC_GT,
                        XXXXXXX,   XXXXXXX,   XXXXXXX,     XXXXXXX,   XXXXXXX,   XXXXXXX
    )
};

// Requires ENCODER_MAP_ENABLE = yes in rules.mk
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [LAYER_BASE] = { ENCODER_CCW_CW(KC_BRID, KC_BRIU), ENCODER_CCW_CW(RGB_HUI, RGB_HUD), ENCODER_CCW_CW(KC_VOLD, KC_VOLU), ENCODER_CCW_CW(RGB_SAI, RGB_SAD) },
    [LAYER_SYMBOLS] = { ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(RGB_HUI, RGB_HUD), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(RGB_SAI, RGB_SAD) },
    [LAYER_NAVIGATION] = { ENCODER_CCW_CW(KC_BRID, KC_BRIU), ENCODER_CCW_CW(RGB_HUI, RGB_HUD), ENCODER_CCW_CW(KC_VOLD, KC_VOLU), ENCODER_CCW_CW(RGB_SAI, RGB_SAD) },
    [LAYER_SYSTEM] = { ENCODER_CCW_CW(KC_BRID, KC_BRIU), ENCODER_CCW_CW(RGB_HUI, RGB_HUD), ENCODER_CCW_CW(KC_VOLD, KC_VOLU), ENCODER_CCW_CW(RGB_SAI, RGB_SAD) },
    [LAYER_4] = { ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS) },
    [LAYER_5] = { ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(MS_WHLD, MS_WHLU), ENCODER_CCW_CW(KC_TRNS, KC_TRNS) },
    [LAYER_6] = { ENCODER_CCW_CW(RGB_RMOD, RGB_MOD), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(RGB_SPI, RGB_SPD), ENCODER_CCW_CW(KC_TRNS, KC_TRNS) },
    [LAYER_7] = { ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS) },
    [LAYER_8] = { ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS), ENCODER_CCW_CW(KC_TRNS, KC_TRNS) }
};

// Requires COMBO_ENABLE = yes in rules.mk
const uint16_t PROGMEM combo_0[] = { KC_Q, KC_W, COMBO_END };
const uint16_t PROGMEM combo_1[] = { KC_Z, KC_X, COMBO_END };
const uint16_t PROGMEM combo_2[] = { RGUI_T(KC_J), RALT_T(KC_K), RCTL_T(KC_L), COMBO_END };
const uint16_t PROGMEM combo_3[] = { LT(LAYER_4, KC_SPC), LT(LAYER_SYSTEM, KC_SPC), COMBO_END };
const uint16_t PROGMEM combo_4[] = { MO(LAYER_SYMBOLS), MO(LAYER_NAVIGATION), COMBO_END };
const uint16_t PROGMEM combo_5[] = { LALT_T(KC_D), LGUI_T(KC_F), LCTL_T(KC_S), COMBO_END };
const uint16_t PROGMEM combo_6[] = { RCTL_T(KC_L), RSFT_T(KC_SCLN), COMBO_END };
const uint16_t PROGMEM combo_7[] = { KC_UP, KC_DOWN, COMBO_END };
const uint16_t PROGMEM combo_8[] = { KC_UP, KC_RGHT, COMBO_END };
combo_t key_combos[] = {
    COMBO(combo_0, KC_ESC),
    COMBO(combo_1, KC_TAB),
    COMBO(combo_2, KC_ENT),
    COMBO(combo_3, MO(LAYER_8)),
    COMBO(combo_4, CW_TOGG),
    COMBO(combo_5, MO(LAYER_5)),
    COMBO(combo_6, KC_BSPC),
    COMBO(combo_7, LALT(KC_LEFT)),
    COMBO(combo_8, LALT(KC_RGHT))
};

bool process_record_user(uint16_t keycode, keyrecord_t *record) {
    switch (keycode) {
        case MC_4:
            if (record->event.pressed) {
                SEND_STRING("Ilia");
            }
            return false;
        case MC_5:
            if (record->event.pressed) {
                SEND_STRING("Murzinov");
            }
            return false;
        case MC_6:
            if (record->event.pressed) {
                SEND_STRING("murz42@gmail.com");
            }
            return false;
    }
    return true;
}
