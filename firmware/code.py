import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.keys import KC

keyboard = KMKKeyboard()

keyboard.row_pins = (board.GP2, board.GP3, board.GP4)
keyboard.col_pins = (board.GP16, board.GP17, board.GP18, board.GP19)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.modules.append(Layers())

# Layer cycle key: fixed at col 3 / row 2 (bottom right) on every layer.
# On layer 0 it toggles layer 1; on layer 1 the TRNS falls through to that
# same TG(1), which toggles back. Net effect: NAV <-> MODEL <-> NAV.
CYCLE = KC.TG(1)

# ---------------------------------------------------------------- Layer 0
# Navigation - Blender numpad views.
#
#   Top (NP7)    Orbit Up (NP8)    Persp/Ortho (NP5)   Camera (NP0)
#   Orbit L(NP4) Frame All (Home)  Orbit R (NP6)       View Sel (NP.)
#   Front (NP1)  Orbit Dn (NP2)    Back (Ctrl+NP1)     -> Layer
NAV = [
    KC.KP_7, KC.KP_8, KC.KP_5, KC.KP_0,
    KC.KP_4, KC.HOME, KC.KP_6, KC.COMMA,
    KC.KP_1, KC.KP_2, KC.LCTL(KC.KP_1), CYCLE,
]

# ---------------------------------------------------------------- Layer 1
# Modeling - edit-mode tools.
#
#   Grab (G)     Rotate (R)        Scale (S)           Edit Mode (Tab)
#   Extrude (E)  Inset (I)         Loop Cut (Ctrl+R)   Box Select (B)
#   Merge (M)    Make Face (F)     Delete (X)          -> Layer
MODEL = [
    KC.G, KC.R, KC.S, KC.TAB,
    KC.E, KC.I, KC.LCTL(KC.R), KC.B,
    KC.M, KC.F, KC.X, KC.TRNS,
]

keyboard.keymap = [NAV, MODEL]

# Encoder: A=GP15, B=GP14, push=GP13
encoder_handler = EncoderHandler()
encoder_handler.pins = ((board.GP15, board.GP14, board.GP13),)
encoder_handler.map = (
    # (CCW, CW, push)
    ((KC.KP_MINUS, KC.KP_PLUS, KC.KP_9),),                      # Nav:   zoom out / in / flip view
    ((KC.LCTL(KC.Z), KC.LCTL(KC.LSFT(KC.Z)), KC.Z),),           # Model: undo / redo / shading pie
)
keyboard.modules.append(encoder_handler)

keyboard.go()
