# Learn With Champak — From Zero to Webcam Face Recognition

This is an educational, local, consent-based prototype and a matching bilingual Classroom2 lesson. The complete Python source is included. YuNet and SFace are pretrained models from OpenCV Zoo; the application is built from scratch, but the neural networks are not trained in this project.

## Run it (Windows desktop recommended)

1. Install Python 3.10–3.12 and ensure `python --version` works in a terminal. Extract the whole ZIP to a writable folder.
2. Open the terminal in the extracted `face-recognition-masterclass` folder. Run `setup-windows.bat`, or run these commands separately:

```sh
python -m pip install -r requirements.txt
python download_models.py
python -m unittest discover -s tests -v
```

On macOS/Linux with a desktop display, run `bash setup.sh`, using a virtual environment if needed. Avoid headless OpenCV packages and browser-only Python interpreters; this application needs local camera access and graphical OpenCV windows. The two ONNX files are downloaded from official OpenCV Zoo URLs once (internet needed). The ZIP includes their downloader, not the model weights. If the downloads fail, save the actual binary files from the model repository pages in `models/`; Git LFS pointer files are not valid models.

## Run the demonstrations in order

```sh
python camera_test.py
python camera_test.py --live
python face_system.py enroll P001 "Volunteer A"
python face_system.py enroll P002 "Volunteer B"
python face_system.py list
python face_system.py recognize
```

During enrollment obtain informed consent first, then type `yes` in the terminal. Use one consenting adult volunteer in the frame. Press SPACE to collect each of five face samples, changing angle/expression slightly between samples. Q cancels enrollment; an incomplete enrollment is not saved. Use ASCII names for this demonstration because OpenCV's standard drawing font has limited Unicode support. In recognition, Q exits. Keep uninvolved people out of the frame.

Default webcam index is 0. If that camera is not available, close other camera apps, allow camera access in OS settings, then try another index:

```sh
python camera_test.py --live --camera 1
python face_system.py --camera 1 recognize
```

Default cosine threshold is 0.50; default separation margin is 0.05. These are demonstration choices, not universal recommendations or confidence probabilities. Test with independent samples before tuning. For example, a stricter threshold can be specified:

```sh
python face_system.py recognize --threshold 0.60 --margin 0.05
```

Use `python face_system.py delete P001` to remove a person's stored embeddings. Closing and restarting the program keeps enrollment data in `faces.json`. The repository begins with no actual biometric data; the program creates the file after successful enrollment. The JSON database is not encrypted, and this prototype has no liveness detection. Do not deploy for consequential decisions or covert recognition; any practical attendance application needs informed opt-in, secure storage, accuracy assessment and a manual alternative. Delete test data after the lesson. Never display real embeddings publicly in the video.

## Classroom2 lessons

Open either JSON in your Classroom2 player:

https://editor.learnwithchampak.live/classroom2/

- `classroom2/face-recognition-zero-to-webcam-english-classroom2.json`
- `classroom2/face-recognition-zero-to-webcam-hinglish-classroom2.json`

Each has 37 scenes. Opening learning goals; bilingual Champuter/Anita dialogue; original self-contained schematic visuals; progressive code pages from the actual Python source; screen → fullscreen → hold → return; wide camera before dialogue; varied voice rate, pitch and emphasis. The code slides refer to the included `face_system.py`; use that complete file instead of concatenating snippets in the order shown. The JSONs follow the existing `lwc-classroom-project` v1 scene/action and embedded `assets` structure. Playback has not been verified in Classroom2 itself.

**Important:** The live-webcam cues are clearly marked illustrative screens, not fabricated camera footage. The Classroom2 JSON is the narrated teaching project, not the native Python program. Run the Python source separately and capture the real desktop/webcam demonstrations; replace or edit in the recorded footage between marked scenes. Follow `RECORDING-CHECKLIST.md`. Use a gentle instrumental background track licensed for the video; duck it under narration in your video editor. No music track is bundled because the checked template does not specify a verified music action.

Standalone Markdown screenplays are provided in both languages, as well as the lesson generator `build_lessons.py` (run it from any directory to rebuild the two JSONs from the included source).

## Verification

Automated unit tests exercise cosine similarity, zero-vector handling, known/unknown/uncertain classification, empty database, and saving/loading JSON using synthetic vectors. They do not test webcam hardware, neural model loading or recognition quality. Source syntax and JSON/embedded XML were validated in the build environment; actual webcam and Classroom2 playback need a local test.
