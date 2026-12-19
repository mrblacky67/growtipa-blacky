"""Review the actual encoded flower pass, including the first frame of black."""
from pathlib import Path
from deliver import cv, np, Image, sheet, part
from chart import BLACK
def review():
    cap=cv.VideoCapture(str(part))
    cap.set(1,681)
    frames={}
    choice=[681,687,697,704,706,707,708,709,710,711,712,713,716,719,722,725,727,729,732,733]
    for k in range(681,BLACK+1):
        ok,a=cap.read()
        assert ok and (int(a.max())<8)==(k==BLACK),k
        if k in choice:
            frames[k]=Image.fromarray(cv.cvtColor(a,cv.COLOR_BGR2RGB))
    cap.release()
    sheet(frames,choice,'Garden.jpg',4,326)
    assert np.array_equal(np.asarray(frames[732]),np.asarray(Image.open('Final/Match pose.png')))
    print('Garden sequence, handoff pose and cut verified')
if __name__=='__main__':review()
