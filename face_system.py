"""Learn With Champak: local, consent-based webcam face recognition prototype."""
import argparse
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
DATABASE = ROOT / 'faces.json'
DETECTOR_MODEL = ROOT / 'models' / 'face_detection_yunet_2023mar.onnx'
RECOGNIZER_MODEL = ROOT / 'models' / 'face_recognition_sface_2021dec.onnx'
THRESHOLD = 0.50
MIN_MARGIN = 0.05


# --- DATABASE ---
def load_database(path=DATABASE):
    if not path.exists():
        return {}
    with path.open('r', encoding='utf-8') as file:
        database = json.load(file)
    if not isinstance(database, dict):
        raise ValueError('Invalid database: expected a JSON object')
    return database


def save_database(database, path=DATABASE):
    temporary = path.with_suffix('.tmp')
    with temporary.open('w', encoding='utf-8') as file:
        json.dump(database, file, indent=2, ensure_ascii=False, allow_nan=False)
    temporary.replace(path)


# --- SIMILARITY ---
def similarity(a, b):
    a = np.asarray(a, dtype=np.float32).reshape(-1)
    b = np.asarray(b, dtype=np.float32).reshape(-1)
    if a.shape != b.shape or not a.size:
        raise ValueError('Embeddings must have equal nonzero length')
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if not np.isfinite(denominator) or denominator == 0:
        return -1.0
    score = np.dot(a, b) / denominator
    return float(np.clip(score, -1, 1)) if np.isfinite(score) else -1.0


# --- IDENTIFY ---
def identify(embedding, database, threshold=THRESHOLD, margin=MIN_MARGIN):
    matches = []
    for person_id, person in database.items():
        scores = [similarity(embedding, sample)
                  for sample in person['embeddings']]
        if scores:
            matches.append((max(scores), person_id))
    if not matches:
        return 'Unknown', None
    matches.sort(reverse=True)
    best_score, best_id = matches[0]
    if best_score < threshold:
        return 'Unknown', best_score
    if len(matches) > 1 and best_score - matches[1][0] < margin:
        return 'Uncertain', best_score
    return database[best_id]['name'], best_score


# --- MODELS ---
class FaceEngine:
    def __init__(self):
        import cv2
        self.cv2 = cv2
        for model in (DETECTOR_MODEL, RECOGNIZER_MODEL):
            if not model.exists():
                raise FileNotFoundError(f'{model.name} missing. Run download_models.py first.')
        self.detector = cv2.FaceDetectorYN.create(
            str(DETECTOR_MODEL), '', (320, 320), 0.9)
        self.recognizer = cv2.FaceRecognizerSF.create(
            str(RECOGNIZER_MODEL), '')

    def detect_faces(self, image):
        height, width = image.shape[:2]
        self.detector.setInputSize((width, height))
        _, faces = self.detector.detect(image)
        return [] if faces is None else faces

    def get_embedding(self, image, face):
        aligned = self.recognizer.alignCrop(image, face)
        feature = self.recognizer.feature(aligned)
        return feature.flatten()


# --- CAMERA ---
def open_camera(index=0):
    import cv2
    camera = cv2.VideoCapture(index)
    if not camera.isOpened():
        camera.release()
        raise RuntimeError('Cannot open webcam. Check permissions or camera index.')
    return camera


def draw_face(image, face, label, color):
    import cv2
    x, y, w, h = map(int, face[:4])
    cv2.rectangle(image, (x, y), (x+w, y+h), color, 2)
    cv2.putText(image, label, (max(0, x), max(25, y-10)),
                cv2.FONT_HERSHEY_SIMPLEX, .65, color, 2)


def status(image, message):
    import cv2
    cv2.rectangle(image, (0, 0), (image.shape[1], 38), (25, 25, 25), -1)
    cv2.putText(image, message, (8, 26), cv2.FONT_HERSHEY_SIMPLEX,
                .55, (255, 255, 255), 1, cv2.LINE_AA)


# --- ENROLL ---
def enroll(person_id, name, index=0):
    database = load_database()
    if person_id in database:
        print('This ID already exists. Delete it first to re-enroll.')
        return
    if not person_id.strip() or not name.strip() or name in ('Unknown', 'Uncertain'):
        raise ValueError('Please provide a valid ID and name.')
    print('Enroll only a consenting adult volunteer. Five embeddings will be stored locally.')
    if input('Has this person given informed consent? (yes/no): ').strip().lower() != 'yes':
        print('Cancelled. Nothing saved.')
        return
    engine = FaceEngine()
    cv2 = engine.cv2
    camera = open_camera(index)
    samples = []
    try:
        while len(samples) < 5:
            success, frame = camera.read()
            if not success:
                print('Camera read failed')
                break
            faces = engine.detect_faces(frame)
            display = frame.copy()
            usable = len(faces) == 1 and min(faces[0][2], faces[0][3]) >= 100
            for face in faces:
                draw_face(display, face, 'Ready' if usable else 'Show one clear face',
                          (0, 255, 0) if usable else (0, 165, 255))
            prompt = 'SPACE to capture' if usable else 'Show one large face'
            status(display, f'Samples {len(samples)}/5 | {prompt} | Q cancel')
            cv2.imshow('Enrollment', display)
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            if key == ord(' ') and usable:
                embedding = engine.get_embedding(frame, faces[0])
                if np.all(np.isfinite(embedding)) and np.linalg.norm(embedding) > 0:
                    samples.append(embedding.tolist())
                    print('Captured:', len(samples), '- change angle or expression slightly')
    finally:
        camera.release()
        cv2.destroyAllWindows()
    if len(samples) == 5:
        database[person_id] = {'name': name, 'embeddings': samples}
        save_database(database)
        print('Enrollment complete:', name)
    else:
        print('Enrollment cancelled. Nothing saved.')


# --- RECOGNIZE ---
def recognize(index=0, threshold=THRESHOLD, margin=MIN_MARGIN):
    database = load_database()
    if not database:
        print('Enroll at least one person first.')
        return
    print('Run only with consenting people in the camera frame. Q exits.')
    engine = FaceEngine()
    cv2 = engine.cv2
    camera = open_camera(index)
    try:
        while True:
            success, frame = camera.read()
            if not success:
                print('Camera read failed')
                break
            faces = engine.detect_faces(frame)
            display = frame.copy()
            for face in faces:
                if min(face[2], face[3]) < 100:
                    draw_face(display, face, 'Move closer', (0, 255, 255))
                    continue
                embedding = engine.get_embedding(frame, face)
                name, score = identify(embedding, database, threshold, margin)
                color = (0, 0, 255) if name in ('Unknown', 'Uncertain') else (0, 255, 0)
                label = name if score is None else f'{name} ({score:.2f})'
                draw_face(display, face, label, color)
            status(display, 'Live recognition | Q exit' if len(faces) else 'No face detected | Q exit')
            cv2.imshow('Live Face Recognition', display)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


# --- MAIN ---
def main():
    parser = argparse.ArgumentParser(description='Learn With Champak | Webcam face recognition')
    parser.add_argument('--camera', type=int, default=0, help='Camera index; default 0')
    sub = parser.add_subparsers(dest='mode', required=True)
    enroll_parser = sub.add_parser('enroll')
    enroll_parser.add_argument('person_id')
    enroll_parser.add_argument('name')
    recognition_parser = sub.add_parser('recognize')
    recognition_parser.add_argument('--threshold', type=float, default=THRESHOLD)
    recognition_parser.add_argument('--margin', type=float, default=MIN_MARGIN)
    sub.add_parser('list')
    delete_parser = sub.add_parser('delete')
    delete_parser.add_argument('person_id')
    args = parser.parse_args()
    if args.mode == 'enroll':
        enroll(args.person_id, args.name, args.camera)
    elif args.mode == 'recognize':
        if not 0 <= args.threshold <= 1 or not 0 <= args.margin <= 2:
            parser.error('Threshold must be 0..1 and margin 0..2.')
        recognize(args.camera, args.threshold, args.margin)
    elif args.mode == 'list':
        for person_id, person in load_database().items():
            print(person_id, person['name'], len(person['embeddings']), 'samples')
    else:
        database = load_database()
        if args.person_id in database:
            del database[args.person_id]
            save_database(database)
            print('Deleted:', args.person_id)
        else:
            print('ID not found')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, ImportError) as error:
        raise SystemExit(f'Error: {error}')
