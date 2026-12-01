import types
import numpy as np

MATH = types.SimpleNamespace(
    sin=np.sin,   cos=np.cos,   tan=np.tan,
    asin=np.arcsin, acos=np.arccos, atan=np.arctan, atan2=np.arctan2,
    sqrt=np.sqrt, exp=np.exp,
    log=np.log,   log2=np.log2, log10=np.log10,
    pow=np.power, fabs=np.fabs, abs=np.fabs,
    floor=np.floor, ceil=np.ceil,
    hypot=np.hypot, sinh=np.sinh, cosh=np.cosh, tanh=np.tanh,
    fmod=np.fmod,
    pi=np.pi, e=np.e, inf=np.inf,
    fract=lambda a: a - np.floor(a),
)
