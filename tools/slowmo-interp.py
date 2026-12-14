# オプティカルフロー（DIS）でコマの間を等間隔に補間してスローにする
import cv2,numpy as np,sys,subprocess
src,dst,k=sys.argv[1],sys.argv[2],int(sys.argv[3])
c=cv2.VideoCapture(src);fr=[]
while True:
    ok,x=c.read()
    if not ok:break
    fr.append(x)
h,w=fr[0].shape[:2]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
for i in range(len(fr)-1):
    A,B=fr[i],fr[i+1]
    ga,gb=cv2.cvtColor(A,cv2.COLOR_BGR2GRAY),cv2.cvtColor(B,cv2.COLOR_BGR2GRAY)
    fab=dis.calc(ga,gb,None); fba=dis.calc(gb,ga,None)
    p.stdin.write(A.tobytes())
    for j in range(1,k):
        t=j/k
        wa=cv2.remap(A,gx-t*fab[...,0]*-1*-1 if False else gx+(-t)*(-fba[...,0])*0+(-t)*fab[...,0]*0+ -t*(-fba[...,0]),gy+ -t*(-fba[...,1]),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        wb=cv2.remap(B,gx+ -(1-t)*(-fab[...,0]),gy+ -(1-t)*(-fab[...,1]),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        p.stdin.write(cv2.addWeighted(wa,1-t,wb,t,0).tobytes())
p.stdin.write(fr[-1].tobytes());p.stdin.close();p.wait()
