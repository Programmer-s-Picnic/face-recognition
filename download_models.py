"""Download the original OpenCV Zoo ONNX model files, not Git LFS pointers."""
from pathlib import Path
from urllib.request import Request, urlopen
import shutil

ROOT = Path(__file__).resolve().parent / 'models'
BASE = 'https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/'
MODELS = [('face_detection_yunet', 'face_detection_yunet_2023mar.onnx', 100_000),
          ('face_recognition_sface', 'face_recognition_sface_2021dec.onnx', 10_000_000)]
ROOT.mkdir(exist_ok=True)
for folder, name, minimum in MODELS:
    destination = ROOT / name
    if destination.exists() and destination.stat().st_size >= minimum:
        print('Found:', name)
        continue
    temporary = destination.with_suffix('.part')
    print('Downloading:', name, flush=True)
    try:
        request = Request(f'{BASE}{folder}/{name}', headers={'User-Agent':'LWC-Face-Demo/1.0'})
        with urlopen(request, timeout=90) as response, temporary.open('wb') as output:
            shutil.copyfileobj(response, output)
        if temporary.stat().st_size < minimum:
            raise RuntimeError('Incomplete download; check network access.')
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)
    print('Saved:', destination.name)
print('Both models are ready.')
