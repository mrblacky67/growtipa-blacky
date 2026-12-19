"""Check the actual camera, projected match points, restored faces and mix."""
import film as f
import numpy as np
import soundfile as sf
from pathlib import Path
assert len(f.echoes)==20
assert all(f.stage_frame(a)<f.stage_frame(b) for a,b,*_ in f.echoes)
assert f.bars[0]==247 and f.bars[-1]==444
assert sum(f.onstage(k) and not f.onstage(k-1) for k in range(237,f.CUT))==20
for a,b in zip(f.bars,f.bars[1:]):
    for j in f.attacks(b-a,4):
        phase,pressure,count=f.phase(a+j)
        stroke=f.fingering(phase,pressure,count,a+j)
        assert abs(stroke.pick_y-stroke.neck)<1.e-6
poses=set()
for k in range(f.N):
    if f.onstage(k):continue
    if k<12:
        f.take(k)
        poses.add((f.st.params,f.st.jx,f.st.jy))
    if 49<=k<f.CUT:
        assert f.expression(k,f.phase(k)[0]) in range(16,25)
assert len(poses)==1
print("Static house lens",poses)
for a,b,anchor,*_ in f.echoes:
    assert set(range(a,b)).issubset(map(int,f.band_marks))
    f.take(b)
    q=f.actor(b)
    proj=np.array(f.st.screen(*q[anchor]))
    wanted=f.band_marks[str(b-1)]
    ref='gaze' if anchor=='eye' else anchor
    err=np.linalg.norm(proj-np.array(wanted[ref]))
    assert err < 0.01
    if anchor!='eye':assert abs(q['angle']-wanted['angle'])<1.e-6
    print('Return',b,anchor,'error (px)',round(err,5))
allstems=[]
for name in ('Room','Practice','Build up','Mix'):
    z,r=sf.read(Path('Final',name+'.wav'))
    assert r==48000 and len(z)==f.N*3200 and not np.any(z[3200*f.CUT:])
    assert np.max(abs(z))<.90
    allstems.append(z)
assert np.max(abs(sum(allstems[:3])-allstems[3])) < .000001
power=[np.std(part) for part in np.array_split(allstems[2][(f.CUT-135)*3200:f.CUT*3200],9)]
print('Riser dBFS by second',np.round(20*np.log10(power),1))
assert power[-1] > 3*power[0]
assert power[-1] > 10**(-16/20)
assert power[-1] > 1.7*power[-5]
assert power[-1] > np.std(allstems[1][(f.CUT-15)*3200:f.CUT*3200])
