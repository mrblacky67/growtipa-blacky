"""The Wall • Cut 06 • 4:3 at 15 frames per second."""
from entrance import *
from bisect import bisect_right
band_marks=json.loads(Path('Study/anchors.json').read_text())
def match(k,fr,point,scale):
    # Project the same string point / eyeline to the same screen pixel at the cut.
    a=actor(k)
    b=band_marks[str(fr)]
    ref='gaze' if point=='eye' and fr>=237 else point
    z=b[scale]/a[scale]
    return (a[point][0]-(b[ref][0]-720)/z,a[point][1]-(b[ref][1]-540)/z,1440/z)
pick=match(125,126,'contact','width')
eyes=match(149,148,'eye','s')
# Start exposure, lens centre and width, end lens, defocus radius.
edit=[
 (0,240,172,472,240,172,472,0),
 (12,235,179,452,252,182,418,0),
 (49,218,176,450,228,181,409,0),
 (68,227,245,138,239,242,121,3.2),
 (85,298,96,86,298,93,79,0),
 (92,236,222,224,228,220,211,1.5),
 (109,242,207,111,243,208,103,5.6),
 (118,pick[0]-2,pick[1]+1,pick[2]+5,*pick,4.5),
 (126,0,0,1,0,0,1,0),
 (134,0,0,1,0,0,1,0),
 (149,*eyes,eyes[0]+1,eyes[1]+2,eyes[2]-.8,2.2),
 (168,228,198,322,231,201,289,.5),
 (185,228,218,173,235,219,157,2.3),
 (200,226,244,106,232,245,98,4),
 (214,243,204,107,245,207,102,5),
 (226,258,249,64,261,248,58,6),
 ]
# Match each return to the last stage frame. The actor then moves through the frame.
# Keep lens movement independent of the high frequency strumming.
first=match(246,247,'contact','width')
edit.append((237,first[0]-1,first[1]+1,first[2]+3,*first,5))
for j,(a,b,point,*_) in enumerate(echoes):
 end=echoes[j+1][0] if j+1<len(echoes) else CUT
 x,y,w=match(b,b-1,point,'s' if point=='eye' else 'width')
 delta=.012*(end-b)/10
 edit.extend([(a,0,0,1,0,0,1,0),
              (b,x,y,w,x+.45,y+.22,w*(1-delta),5 if w<90 else 2.2)])
edit.append((CUT,240,180,480,240,180,480,0))
marks=[s[0] for s in edit]+[N]
def take(k):
 idx=bisect_right(marks,k)-1
 if onstage(k):return idx
 begin()
 if k>=CUT:
    st.grade=(1.,1.,1.,0.)
    return idx
 f,x,y,w,X,Y,W1,blur=edit[idx]
 t=k/15;u=(k-f)/(marks[idx+1]-f-1)
 a=.74*sm(u)+.26*u
 x+=a*(X-x);y+=a*(Y-y);w+=a*(W1-w)
 st.expval=.962;st.vign=.632;st.satval=.87;st.bloom=.746
 st.grade=(1.,1.,.956,1.)
 handheld=0. if f==0 or k in (125,149,246) or (k>=247 and k==f) else 1
 j=step(165,260,k)*[1.,-.46,.14,0][min(3,k-f)]
 st.jx=(1.22*sin(2.71*t)+.61*cos(4.36*t)+.38*cos(10.32*t)+2.2*j)*handheld/1440
 st.jy=(1.17*cos(3.12*t)+.49*sin(5.67*t)+.37*cos(8.5*t)-4.9*j)*handheld/1080
 setcam3(x,y,1440/w,0,(x-235)*.055,(y-182)*.062,.063)
 if f==0:exterior(k*21/11);return idx
 if f==12:passage(k+16);return idx
 d=sun(k)
 room(k,d,blur)
 cc=key(k,d)
 if f!=85:
    shadow(232,278,2.65,.95)
    actor(k,cc)
 front(k,d)
 return idx

def finish(k):
 # Stage is already lit, post-processed and grained once by Scene 1.
 if onstage(k):
    with Image.open(f'Study/band/{k:03}.png') as img:
        frame.color_attachments[0].write(img.convert('RGB').tobytes())
 else:st.finish(k)
def output(k):
 finish(k)
 return Image.frombytes('RGB',(W,H),frame.read(components=3,alignment=1))
