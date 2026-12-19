import subprocess, numpy as np, mediapipe as mp, json
from mediapipe.tasks.python import vision, BaseOptions
import sys
# python3 scripts/face.py ../../input/video.mp4 9.3 13.8 300,600,700,700   (баштоо, бүтүү, бет аймагы x,y,w,h)
W,H=1080,1920
SRC=sys.argv[1]; a,b=float(sys.argv[2]),float(sys.argv[3])
X0,Y0,CW,CH=[int(v) for v in sys.argv[4].split(',')]
fl=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=open('models/face_landmarker.task','rb').read()),num_faces=1,
    min_face_detection_confidence=0.3,min_face_presence_confidence=0.3))
dec=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',SRC,'-vf',f'scale={W}:{H},fps=30,crop={CW}:{CH}:{X0}:{Y0}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
face={};i=round(a*30)
while True:
    buf=dec.stdout.read(CW*CH*3)
    if len(buf)<CW*CH*3: break
    rgb=np.frombuffer(buf,np.uint8).reshape(CH,CW,3)
    r=fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(rgb)))
    if r.face_landmarks:
        L=r.face_landmarks[0]; P=lambda k:[L[k].x*CW+X0,L[k].y*CH+Y0]
        face[i]=dict(ro=P(33),ri=P(133),li=P(362),lo=P(263),br=P(168),tl=P(127),tr=P(356),re_top=P(159),le_top=P(386))
    i+=1
json.dump(face,open('face.json','w')); print('face frames',len(face),'of',i-round(a*30))
