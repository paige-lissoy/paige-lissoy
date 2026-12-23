import numpy as np, sys
from PIL import Image, ImageOps
pairs={'BF19AA59-9125-49E6-9129-32F006604BDA.jpg':('tb','ba1'),'IMG_0094.JPG':('tb','ba2'),'IMG_0125.JPG':('tb','ba3'),
'IMG_9758.JPG':('tb','ba4'),'IMG_9767.JPG':('tb','ba5'),'JET PLASMA RESULTS.jpg':('lr','ba6'),'jet plasma results 2.JPG':('lr','ba7')}
def bbox(a):
    g=a.astype(float).mean(2); m=(g<235)&(np.abs(a[...,0].astype(int)-a[...,1])<200)
    # drop near-uniform border rows/cols
    rs=np.where(a.std(axis=(1,2))>12)[0]; cs=np.where(a.std(axis=(0,2))>12)[0]
    return rs[0],rs[-1],cs[0],cs[-1]
for f,(o,n) in pairs.items():
    im=ImageOps.exif_transpose(Image.open('raw/'+f)).convert('RGB'); a=np.asarray(im)
    ax=1 if o=='tb' else 0
    prof=a.astype(float).std(axis=(ax,2)) if o=='tb' else a.astype(float).std(axis=(0,2))
    L=len(prof); lo,hi=int(L*.4),int(L*.6); cut=lo+int(np.argmin(prof[lo:hi]))
    halves=[a[:cut],a[cut:]] if o=='tb' else [a[:,:cut],a[:,cut:]]
    for k,h in zip(('before','after'),halves):
        r0,r1,c0,c1=bbox(h); h=h[r0+8:r1-8,c0+8:c1-8]
        Image.fromarray(h).save(f'work/ba/{n}_{k}.jpg',quality=92); print(n,k,h.shape)
