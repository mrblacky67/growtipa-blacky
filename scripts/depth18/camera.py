"""After the Bell / Depth. Absolute lens keys on a 1200 x 675 stage.

Integer and fractional edit frames at 24 fps. Keep the shutter within the
current cut. The roll column below is in degrees. lens() returns radians.
No CV or renderer dependencies. See README.md for source observations.
"""
from bisect import bisect_right
from math import exp, log, radians

# One set of keys per hard cut. An end key describes the limit at the cut
# and is not interpolated across it. The camera is locked on unlisted cuts.
CUTS = (0,27,45,63,66,87,106,112,123,137,162,214,231,255,258,274,291,316,
        330,336,350,364,378,409,418,441,472,500,529,546,562,578,591,622,681,742,794,817)
HOME = (600.,337.5,1.,0.)
_SHOTS = (
 # The eye opens after the first quiet beat. The actress provides the lean.
 ((27,589,343,1.018,.54),(30,592,342,1.022,.47),
  (33.7,607,330,1.071,-.29),(37,605,332,1.081,-.31),(45,602,334,1.085,-.30)),
 # Hold on the silhouette after the fast part of the fall.
 ((45,692,371,1.553,-3.42),(47,684,368,1.525,-3.42),
  (51,646,348,1.193,-3.28),(54.5,613,345,1.080,-3.18),
  (58,605,349,1.065,-3.16),(63,597,354,1.060,-3.12)),
 ((66,600,337.5,1.103,0), (69,600,337.5,1.038,0),
  (73,600,337.5,1.023,0), (87,600,337.5,1.001,0)),
 # Tower reveal, then a short lead to the path of the shooting star.
 ((87,576,294,1.262,-1.67), (89,578,295,1.247,-1.62),
  (95,599,343,1.063,-.63), (99,602,345,1.055,-.54),
  (106,620,329,1.047,-.52)),
 # Match the falling debris across the white flash into the portal.
 ((112,604,385,1.181,1.14),(115.6,610,342,1.084,1.10),
  (118,611,336,1.071,1.05),(123,615,333,1.066,1.00)),
 ((123,542,326,1.762,.97),(128,534,323,1.797,.95),(137,531,321,1.803,.94)),
 ((137,600,329,1.095,0), (142,600,332,1.058,0),
  (158,600,334,1.024,0), (160.2,600,342,1.017,0), (162,600,366,1.009,0)),
 ((162,594,293,1.099,0), (165,596,329,1.066,0), (169,597,340,1.054,0),
  (180,598,344,1.051,0), (183,600,350,1.041,0),
  (190,601,352,1.039,0), (194,603,359,1.027,0), (208,605,363,1.025,0),
  (211,605,365,1.073,0), (212.6,605,371,1.195,0), (214,605,388,1.347,0)),
 # Two related angles on the same character, maintaining the vertical direction.
 ((214,617,355,1.016,-.35), (218,615,348,1.036,-.33), (231,614,340,1.050,.09)),
 ((231,612,343,1.019,-.56), (240,610,333,1.038,-.07), (255,608,324,1.063,.49)),
 ((258,595,367,1.043,-1.05), (262,597,353,1.054,-1.36), (274,602,322,1.074,-2.03)),
 # Look, answer, handoff. An accelerating look cuts to a slower wide with
 # the same inclination. The last insert relaxes as the hand reaches out.
 ((274,579,353,1.014,.3),(279,582,351,1.020,.26),
  (288,596,344,1.11,.12),(291,603,337,1.166,.08)),
 ((291,599,344,1.015,.07),(299,592,341,1.046,.01),(316,588,339,1.052,-.07)),
 ((316,620,342,1.075,-.13),(320,612,339,1.059,-.18),(330,610,338,1.055,-.21)),
 ((336,599,328,1.016,0), (340,601,345,1.016,0), (350,601,349,1.016,0)),
 # Opposed, damped settles between two snapshot cuts. The album locks while
 # focus racks and the shutter fires. Reticles are drawn in screen space.
 ((350,585,344,1.04,0),(353.7,601,335,1.04,0),(357,598,338,1.04,0),(364,598,337,1.04,0)),
 ((364,610,343,1.032,0),(368,598,335,1.032,0),(372,601,337,1.032,0),(378,601,337,1.032,0)),
 ((378,603,340,1.021,0),(388,599,334,1.018,0),(409,600,335,1.017,0)),
 ((418,618,330,1.019,0), (426,610,334,1.029,0), (441,594,339,1.038,0)),
 ((441,608,334,1.046,-.1), (446,608,337,1.046,-.35),
  (458,607,338,1.041,-.25), (472,610,337,1.023,.25)),
 ((472,602,337.5,1.022,0), (500,596,337.5,1.010,0)),
 ((500,626,323,1.012,.36), (505,616,340,1.061,.28),
  (514,622,340,1.049,-.15), (529,627,340,1.047,-.44)),
 # Three downbeats. Follow a shared vanishing point with controlled, increasingly
 # late accelerations. The fourth wide removes the kick to release tension.
 ((529,600,330,1.006,0),(534,600,333,1.024,0),(540,600,341,1.108,0),
  (544,600,346,1.144,0),(546,600,346,1.146,0)),
 # Truck past the city lights while holding the vanishing point.
 ((546,599,336,1.03,0),(553,600,338,1.041,0),(562,601,339,1.044,0)),
 # The third beat lands, then stays readable for the last few exposures.
 ((562,599,334,1.009,0),(565,599,335,1.023,0),(572,600,347,1.164,-.16),
  (575,600,348,1.184,-.16),(578,600,348,1.185,-.16)),
 ((578,600,337.5,1.015,0),(582,605,335,1.022,0),(591,616,327,1.026,0)),
 ((591,631,345,1.076,1.01), (597,612,350,1.048,.66),
  (608,599,341,1.041,.21), (622,602,337,1.047,-.55)),
 # Ending. Diagonal release into the sky, then a nearly stationary portrait.
 # Hold the silhouette on the right third through both framings.
 ((622,584,363,1.048,-.14),(629,586,361,1.047,-.14),
  (658,607,328,1.033,.04),(675,612,321,1.029,.07),(681,612,321,1.029,.07)),
 ((681,591,336,1.029,.07),(701,597,337,1.046,.03),(727,598,337,1.051,0),(742,598,337,1.051,0)),
)

def _slope(a, b, left, right):
    if a*b <= 0:
        return 0.
    # Weighted harmonic mean. Preserve the intended plateaux and reversals.
    return 3*(left+right)/((2*right+left)/a+(right+2*left)/b)

def _build(keys):
    time = tuple(row[0] for row in keys)
    pose = [(x,y,log(z),radians(a)) for _,x,y,z,a in keys]
    dt = [b-a for a,b in zip(time,time[1:])]
    vel = [tuple((v-u)/d for u,v in zip(a,b)) for a,b,d in zip(pose,pose[1:],dt)]
    slope = [vel[0]]
    for j in range(1,len(vel)):
        slope.append(tuple(_slope(a,b,dt[j-1],dt[j]) for a,b in zip(vel[j-1],vel[j])))
    slope.append(vel[-1])
    return time,pose,dt,slope

_MOVES = {shot[0][0]:_build(shot) for shot in _SHOTS}

def lens(f):
    """Absolute stage.setcam parameters at edit frame f, including subframes."""
    if not 0 <= f < CUTS[-1]:
        return HOME
    track = _MOVES.get(CUTS[bisect_right(CUTS,f)-1])
    if not track:
        return HOME
    time,pose,dt,slope = track
    k = bisect_right(time,f)-1
    u = (f-time[k])/dt[k]
    t = u*u*(3.-2.*u)
    l = u*(1.-u)**2*dt[k]
    r = u*u*(u-1.)*dt[k]
    x,y,z,a = (start+(end-start)*t+v0*l+v1*r
               for start,end,v0,v1 in zip(pose[k],pose[k+1],slope[k],slope[k+1]))
    return x,y,exp(z),a

# Signed radial shutter length and focus in mip levels, with zero as a clean
# frame. Use with stage.streak and stage.defoc. All pulses are cut-local.
_FOCUS = {
    27: ((32,.95,.008,.55),),
    45: ((49.8,1.85,-.022,1.09),),
    66: ((66,1.34,-.011,.47),),
    87: ((92,2.12,-.016,.83),),
    106: ((108.5,2.4,-.019,1.15),),
    112: ((113.1,2.05,-.018,2.49),),
    137: ((137.4,1.53,-.011,.73),),
    162: ((163.6,1.85,0,.85),(213.85,1.6,.043,1.12)),
    214: ((214,1.76,.009,.55),),
    258: ((258,1.93,0.,1.30),),
    274: ((290.4,2.2,.012,.5),),
    336: ((337.2,1.68,0,.78),),
    378: ((379.4,2.91,0,1.96),(408.55,1.68,0,.62)),
    500: ((501.2,2.1,.009,.64),),
    529: ((531.1,2.17,0,1.83),(538,1.85,.012,.41)),
    546: ((546.9,1.69,0,1.36),),
    562: ((563,1.97,0,1.52),(569,1.98,.021,.58)),
    578: ((578,1.87,.014,.73),),
    591: ((593.,2.82,0.,1.76),),
    622: ((623,3.66,0.,2.91),),
}

def transition(f):
    """(signed radial streak, focus). Do not add generic blur on every cut."""
    if not 0 <= f < CUTS[-1]:
        return 0.,0.
    streak = focus = 0.
    for when,width,z,d in _FOCUS.get(CUTS[bisect_right(CUTS,f)-1],()):
        weight = exp(-((f-when)/width)**2)
        streak += z*weight
        focus += d*weight
    return streak,focus