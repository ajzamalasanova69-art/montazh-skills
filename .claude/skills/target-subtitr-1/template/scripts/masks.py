import sys, subprocess, numpy as np, cv2, mediapipe as mp, json
from mediapipe.tasks.python import vision, BaseOptions
W,H=1080,1920
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_buffer=open('models/selfie_segmenter.tflite','rb').read()),output_confidence_masks=True))
dec=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}:flags=bilinear,fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{W}x{H}','-r','30','-i','-','-c:v','ffv1','media/mask.mkv'],stdin=subprocess.PIPE)
prev=None; face={}; i=0
while True:
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    rgb=np.frombuffer(buf,np.uint8).reshape(H,W,3)
    small=np.ascontiguousarray(rgb[::2,::2])
    m=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=small)).confidence_masks[0].numpy_view().copy()
    m=cv2.resize(m,(W,H))
    if prev is not None: m=0.6*m+0.4*prev
    prev=m
    a=np.clip((m-0.35)/0.3,0,1); a=cv2.GaussianBlur(a,(0,0),2)
    enc.stdin.write((a*255).astype(np.uint8).tobytes())
    if i%500==0: print(i,flush=True)
    i+=1
enc.stdin.close(); enc.wait()

print('frames',i)
