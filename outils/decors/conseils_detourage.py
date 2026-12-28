import numpy as np, onnxruntime as ort, cv2, sys
from pymatting import estimate_foreground_ml
from PIL import Image
n=sys.argv[1]; hair=np.array(eval(sys.argv[2]))/255.; hy0=int(sys.argv[3])   # hy0 : bas des cheveux (repère 1500)
im=np.array(Image.open(n+'0.jpg').convert('RGB')); H,W=im.shape[:2]; f=W/1500
s=ort.InferenceSession('m/isnet.onnx',providers=['CPUExecutionProvider'])
x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5
m=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; m=(m-m.min())/(m.max()-m.min()); m=cv2.resize(m,(W,H))
y0,y1,x0,x1=[int(v*f) for v in (50,1262,120,1240)]
c=im[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]; k=900/c.shape[1]; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)/255.; m=np.clip(cv2.resize(m,(c.shape[1],c.shape[0])),0,1)
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); hh,w=m.shape
# le fond : une surface lisse, ajustée sur ce qui est sûrement du fond
sur=cv2.dilate((m>.03).astype(np.uint8),K(61))==0; Y,X=np.mgrid[0:hh,0:w]; Y=Y/hh-.5; X=X/w-.5
B=np.stack([X**i*Y**j for i in range(6) for j in range(6-i)],-1); q=np.nonzero(sur.ravel())[0][::7]; bg=np.zeros_like(c)
for ch in range(3): co,*_=np.linalg.lstsq(B.reshape(-1,B.shape[-1])[q],c[...,ch].ravel()[q],rcond=None); bg[...,ch]=(B@co)
print(n,'reste du fond',np.abs(c-bg)[sur].mean()*255)
# cheveux : la part de cheveu dans chaque point, d'après le fond connu
d=hair-bg; ah=np.clip(((c-bg)*d).sum(-1)/(d*d).sum(-1),0,1); ah=np.clip((ah-.10)/.62,0,1)
ab=np.clip((np.abs(c-bg).max(-1)*255-7)/22,0,1); net=np.clip((cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)-.45)/.4,0,1); coeur=net
pres=cv2.GaussianBlur((cv2.dilate((m>.5).astype(np.uint8),K(27))).astype(np.float32),(0,0),6); bande=cv2.GaussianBlur((cv2.dilate((m>.3).astype(np.uint8),K(85))).astype(np.float32),(0,0),8)
ahx=np.maximum(np.maximum(ah*bande,ab*pres*.9),coeur)
if hair.mean()<.5:
    peau=cv2.GaussianBlur(cv2.dilate(((c[...,0]-c[...,2]>.17)&(c[...,0]>.62)).astype(np.uint8),K(5)).astype(np.float32),(0,0),2); dur=np.clip((cv2.GaussianBlur(cv2.erode((m>.9).astype(np.float32),K(13)),(0,0),2)-.3)/.6,0,1); ahx=np.maximum(np.maximum(ah*bande,dur),net*peau)
nor=np.clip((m-.35)/.55,0,1); hy=int((hy0*f-y0)*k); t=np.clip((hy+15-np.arange(hh))/30,0,1)[:,None]
zone=np.zeros((hh,w),np.float32); cv2.fillPoly(zone,[((np.array(eval(sys.argv[4]))*f-[x0,y0])*k).astype(np.int32)],1.); zone=cv2.GaussianBlur(zone,(0,0),5)
a=ahx*zone+nor*(1-zone); a=np.where(a>.985,1,a); a[a<.03]=0
nb,L,st,_=cv2.connectedComponentsWithStats((a>.10).astype(np.uint8),connectivity=8); g=1+np.argmax(st[1:,4]); loin=cv2.dilate((L==g).astype(np.uint8),K(5)); a=a*cv2.GaussianBlur(loin.astype(np.float32),(0,0),1.)
F=np.clip(estimate_foreground_ml(c,a),0,1); part=(a<.9)[...,None]*zone[...,None]; F=F*(1-part*.6)+hair*(part*.6)
o=np.dstack([F,a]).astype(np.float32); np.save(n+'.npy',o)
v=[np.clip(F*a[...,None]+np.array(b)/255*(1-a[...,None]),0,1) for b in ((18,28,60),(20,120,60))]
Image.fromarray((np.hstack(v)*255).astype(np.uint8)).save(n+'_v.jpg')
Image.fromarray((v[0][int((300*f-y0)*k):int((760*f-y0)*k),int((560*f-x0)*k):int((900*f-x0)*k)]*255).astype(np.uint8)).resize((820,1109)).save(n+'_f.jpg')
