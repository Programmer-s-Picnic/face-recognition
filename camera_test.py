"""Stage 1: capture one still image, or show a stream using --live."""
import argparse
import cv2

parser = argparse.ArgumentParser()
parser.add_argument('--live', action='store_true')
parser.add_argument('--camera', type=int, default=0)
args = parser.parse_args()
camera = cv2.VideoCapture(args.camera)
try:
    if not camera.isOpened():
        raise RuntimeError('Unable to open webcam')
    while True:
        success, image = camera.read()
        if not success:
            print('Unable to capture image')
            break
        if not args.live:
            print(image.shape)
        cv2.imshow('Live Camera' if args.live else 'My First Image', image)
        key = cv2.waitKey(1 if args.live else 0) & 0xFF
        if not args.live or key == ord('q'):
            break
finally:
    camera.release()
    cv2.destroyAllWindows()
