import types
import numpy as np


def smoothstep(e0, e1, a):
    k  = np.clip((a - e0) / (e1 - e0), 0, 1)
    return k * k * (3 - 2 * k)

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
    smoothstep = smoothstep,
 )
