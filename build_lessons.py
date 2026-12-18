"""Generate self-contained Classroom2 projects from bilingual teaching beats."""
from pathlib import Path
from html import escape
import base64, json, textwrap, re

ROOT=Path(__file__).resolve().parent
# Each beat preserves the classroom conversation, concept, and production cue.
# Visual text is deliberately kept short and code remains verbatim.
S=[]
def scene(title, hi_title, en, hi, lines, hi_lines=None, visual='cards', code=None, live=False):
    S.append(dict(title=title,hi_title=hi_title,en=en,hi=hi,lines=lines,hi_lines=hi_lines or lines,visual=visual,code=code,live=live))
C='champuter'; A='anita'
scene('What you will learn in this video','What you will learn in this video',
[(C,'Today we start at zero. We will understand how a human recognizes a face, how a computer sees an image, and how to turn that understanding into a real Python webcam application.'),(A,'Will it actually recognize enrolled people and say Unknown when it cannot recognize someone?'),(C,'That is our goal. We will build the entire application, run it on a real webcam, and test it honestly.')],
[(C,'Aaj hum bilkul zero se shuru karenge. Pehle samjhenge ki insaan chehra kaise pehchanta hai, computer image kaise dekhta hai, aur phir isi samajh se Python webcam application banayenge.'),(A,'Kya yeh enrolled logon ko pehchanega aur anjaan chehre ko Unknown batayega?'),(C,'Bilkul, yahi hamara lakshya hai. Poori application banayenge aur asli webcam par test karenge.')],
['Human recognition → pixels → detection','Embeddings → enrollment → comparison','Build and test a live webcam application'],['Insaan ki pehchan → pixels → detection','Embeddings → enrollment → comparison','Python webcam application banayein aur test karein'],'hook')
scene('How did you recognize me?','Tumne mujhe kaise pehchana?',
[(C,'Good morning, Anita!'),(A,'Wait. How did you know that it was me?'),(C,'I recognized your face. But I have never really thought about how.'),(A,'Then before we teach a computer to recognize a face, let us investigate what we do ourselves.')],
[(C,'Good morning, Anita!'),(A,'Ruko. Tumhe kaise pata chala ki main Anita hoon?'),(C,'Maine tumhara chehra pehchan liya. Lekin kabhi socha nahin ki kaise.'),(A,'Toh computer ko sikhane se pehle chalo khud ki pehchanne ki process samjhein.')],['Observe a natural ability','Ask how it works','Turn the idea into software'],['Observe karo','Sawaal poochho','Software ka design banao'],'faces')
scene('Seeing is not recognizing','Dekhna aur pehchanna alag hai',
[(C,'Imagine somebody walking toward us. At first we know there is a person. Then we see a face. Then it seems familiar. Finally we remember the name.'),(A,'Sometimes I know the face but forget the name.'),(C,'Exactly. Person detection, face detection, recognition, and identity lookup are separate operations.')],
[(C,'Socho koi door se hamari taraf aa raha hai. Pehle dikh raha hai ki koi insaan hai. Phir chehra dikhta hai, phir jaana pehchana lagta hai, aur ant mein naam yaad aata hai.'),(A,'Kabhi chehra pehchanti hoon par naam yaad nahin aata.'),(C,'Bilkul. Person detection, face detection, recognition aur identity lookup alag kaam hain.')],['Person → face → familiar? → name'],['Insaan → chehra → pehchana? → naam'],'pipeline')
scene('What remains the same?','Chehre mein kya stable hai?',
[(A,'If I wear glasses, change my hairstyle, or smile, will you still know me?'),(C,'Usually yes. A stored photograph is not an exact description of every future appearance. Human recognition is more holistic than a few measurements.'),(A,'Our software needs features that remain reasonably stable across ordinary changes.')],
[(A,'Main chashma laga loon, hairstyle badal loon ya muskuraoon, toh bhi pehchanoge?'),(C,'Aksar haan. Ek stored photo har naye appearance ke barabar nahin hoti. Insaan poore chehre ki appearance bhi dekhta hai.'),(A,'Toh software ko aise features chahiye jo normal changes mein stable rahein.')],['Same person, different appearance','Glasses • expression • angle'],['Wahi insaan, alag appearance','Chashma • expression • angle'],'faces')
scene('Facial landmarks','Chehre ke landmarks',
[(C,'Nearly everyone has two eyes, a nose and a mouth. What differs is the shape, position and proportion.'),(A,'Can we measure the distance between the eyes or width of the mouth?'),(C,'Yes. Points on the face are called landmarks. Measurements can form an elementary representation, although they are insufficient for accurate recognition.')],
[(C,'Lagbhag sabke do aankhen, naak aur munh hota hai. Farq shape, position aur proportion ka hai.'),(A,'Aankhon ke beech ki doori aur munh ki chaudai naap sakte hain?'),(C,'Haan. Chehre ke points ko landmarks kehte hain. In measurements se basic numerical representation ban sakta hai, par accurate recognition ke liye yeh kaafi nahin hai.')],['Eyes • nose • mouth','Landmark positions and proportions'],['Aankhen • naak • munh','Landmark positions aur proportions'],'landmarks')
scene('Normalization','Normalization: relative measurements',
[(C,'If eye separation is forty pixels and face width is one hundred, the ratio is zero point four. Move closer. They become eighty and two hundred. Divide again.'),(A,'Still zero point four!'),(C,'This is normalization. Under comparable viewing angles, the ratio is less affected by image scale.')],
[(C,'Door se eye separation forty pixels aur face width hundred hai. Ratio zero point four. Paas aao, toh eighty aur two hundred. Dobara divide karo.'),(A,'Phir bhi zero point four!'),(C,'Isse normalization kehte hain. Similar angle par ratio size badalne se kam prabhavit hota hai.')],['40 / 100 = 0.40','80 / 200 = 0.40','Same ratio under scaling'],['40 / 100 = 0.40','80 / 200 = 0.40','Scale badla, ratio wahi'],'scale')
scene('Distance between features','Features ki distance',
[(C,'Imagine three measurements per person. A is zero point four, point three two, point four eight. Our new vector is point three nine, point three three, point four seven.'),(A,'A looks closest.'),(C,'Subtract corresponding values, square the differences, add, and take the square root. This is Euclidean distance. The closest vector is the smallest distance.'),(A,'But three measurements are not enough to recognize every face.')],
[(C,'Maan lo har insaan ke teen measurements hain. A ka vector point four, point three two, point four eight. Naya vector point three nine, point three three, point four seven.'),(A,'A sabse nazdeek hai.'),(C,'Corresponding numbers subtract karo, square karo, jodo aur square root lo. Yeh Euclidean distance hai. Sabse chhoti distance sabse close match.'),(A,'Lekin teen measurements se har chehre ki sahi pehchan nahin ho sakti.')],['A = [0.40, 0.32, 0.48]','Query = [0.39, 0.33, 0.47]','distance = sqrt(sum((a-b)^2)) = 0.0173'],visual='math')
scene('Unknown is a valid result','Unknown bhi ek sahi result hai',
[(A,'What if the best match is actually a stranger?'),(C,'Reject weak matches. The closest stored face may still be too different. Set a threshold and report Unknown when it is not met.'),(A,'So a system must be allowed to say it does not know.')],
[(A,'Agar best match bhi koi anjaan vyakti nikla toh?'),(C,'Weak match ko reject karo. Sabse kareeb stored face bhi bahut alag ho sakta hai. Threshold rakho aur match na mile toh Unknown bolo.'),(A,'Matlab system ko kehna aana chahiye ki mujhe nahin pata.')],['Best score = 0.82 → recognized (example)','Best score = 0.18 → Unknown','A threshold is not a probability'],['Best score = 0.82 → recognized (example)','Best score = 0.18 → Unknown','Threshold probability nahin hai'],'bars')
scene('Architecture: enroll and recognize','System design: enroll aur recognize',
[(C,'Enrollment captures samples from a known consenting volunteer and associates the representations with an ID. Recognition captures a new image, detects and aligns faces, extracts vectors and searches the database.'),(A,'So enrollment is memory, recognition is comparison.'),(C,'Correct. We can now implement the design in Python.')],
[(C,'Enrollment mein consent wale volunteer ke samples lete hain aur ID se representations jodte hain. Recognition mein naya image, face detection, alignment, vector extraction aur database search karte hain.'),(A,'Enrollment matlab memory, recognition matlab comparison.'),(C,'Sahi. Ab Python mein design implement karte hain.')],['Enrollment: Capture → vector → JSON','Recognition: Webcam → detect → vector → compare → name'],visual='pipeline')
scene('How a computer sees an image','Computer image kaise dekhta hai?',
[(C,'An image consists of pixels. A common color pixel has red, green and blue components from zero to two hundred fifty-five. OpenCV normally uses blue, green, red channel order.'),(A,'How many values in a six hundred forty by four hundred eighty color frame?'),(C,'Multiply width, height and three channels. Nine hundred twenty-one thousand six hundred numbers!')],
[(C,'Image chhote pixels se banti hai. Color pixel mein red, green aur blue components zero se two hundred fifty-five tak hote hain. OpenCV normally B G R order use karta hai.'),(A,'Six forty by four eighty image mein kitni values hongi?'),(C,'Width, height aur three channels multiply karo. Nine lakh twenty-one thousand six hundred numbers!')],['640 × 480 × 3 = 921,600','Pixels → numerical array','OpenCV channel order: BGR'],visual='pixels')
scene('Install Python libraries','Python libraries install karein',
[(C,'Open the project folder in a desktop terminal. Install Python dependencies from requirements dot text.'),(A,'What are OpenCV and NumPy?'),(C,'OpenCV provides camera and computer vision functions. NumPy provides numerical arrays and operations. Use a local Python installation, not a browser-only interpreter.')],
[(C,'Project folder local terminal mein kholo. Requirements dot text se dependencies install karo.'),(A,'OpenCV aur NumPy kya hain?'),(C,'OpenCV camera aur computer vision ke functions deta hai. NumPy numerical arrays aur operations ke liye hai. Local Python use karo, browser-only interpreter nahin.')],['python -m pip install -r requirements.txt','OpenCV + NumPy'],visual='terminal')
scene('Capture a single image','Webcam se ek image capture karo',
[(C,'Run camera test dot py. VideoCapture zero opens the default camera. Read returns a success flag and an image. Shape tells us the dimensions. Imshow displays it; release closes the camera.'),(A,'The computer can capture our image, but it has not recognized anything yet.')],
[(C,'Camera test dot py run karo. VideoCapture zero default camera kholta hai. Read success flag aur image deta hai. Shape dimensions batata hai. Imshow image dikhata hai aur release camera band karta hai.'),(A,'Computer image capture kar sakta hai, lekin abhi recognize nahin kar raha.')],['python camera_test.py','Expected shape e.g. (480, 640, 3)'],visual='terminal',code='camera_test.py',live=True)
scene('Turn still images into a video','Images se live video',
[(A,'Why is the picture not moving?'),(C,'Because we captured once. A video is a sequence of frames. The while loop captures a frame, displays it, and repeats. Run the same program with dash dash live and press Q to exit.')],
[(A,'Picture move kyun nahin kar rahi?'),(C,'Kyunki ek baar capture kiya. Video frames ki sequence hai. While loop capture karta hai, display karta hai aur repeat karta hai. Dash dash live ke saath run karo. Q se exit.')],['python camera_test.py --live','Read → display → repeat','Press Q to exit'],visual='pipeline',live=True)
scene('Locate the face','Face detection: chehra kahan hai?',
[(C,'A camera frame contains many objects. Face detection answers where the face is located, not who it belongs to. A rectangle uses x, y, width and height.'),(A,'Then we can extract just the interesting region.')],
[(C,'Frame mein kai objects ho sakte hain. Face detection batata hai chehra kahan hai, yeh nahin ki kis ka hai. Rectangle ke x, y, width aur height hote hain.'),(A,'Toh hum sirf useful region extract kar sakte hain.')],['x, y, width, height','Detection ≠ recognition'],visual='landmarks')
scene('Why use pretrained models?','Pretrained models ki zaroorat',
[(A,'Can we write enough rules to recognize every eye and nose?'),(C,'Different lighting, angles, and appearances make hand-written rules unreliable. Instead use YuNet for detection and landmarks and SFace for learned representations. We build our application from scratch, not the neural networks.'),(A,'So machine learning is introduced because we need a better representation.')],
[(A,'Kya har aankh ya naak ko dhoondhne ke rules likh sakte hain?'),(C,'Lighting, angle aur appearance badalne se rules unreliable honge. YuNet detection aur landmarks ke liye aur SFace learned representation ke liye use karenge. Application scratch se bana rahe hain, neural networks train nahin kar rahe.'),(A,'Toh machine learning ki zaroorat samajh aa gayi.')],['YuNet: locate faces + landmarks','SFace: generate facial embeddings'],visual='pipeline')
scene('Download models and project files','Models aur project structure',
[(C,'Run download models dot py. It downloads original ONNX files from OpenCV Zoo. ONNX is a model exchange format. Our source code and JSON data live in the project folder.'),(A,'The two big model files are downloaded separately. The software will run locally afterwards.')],
[(C,'Download models dot py run karo. Official OpenCV Zoo se original ONNX files aayengi. ONNX model exchange format hai. Source code aur JSON data project folder mein rahenge.'),(A,'Badi model files alag download hongi. Uske baad software locally chalega.')],['python download_models.py','models/face_detection_yunet_2023mar.onnx','models/face_recognition_sface_2021dec.onnx','face_system.py  |  faces.json (created on enrollment)'],visual='terminal')
scene('Build the detection engine','Detection engine banayein',
[(C,'Open face system dot py. FaceEngine loads the two models. The detect faces method sets the input size from the actual frame, then returns every detected face. If the model finds none, return an empty list.'),(A,'And with x, y, width and height we can draw a rectangle. Let us read the important lines.')],
[(C,'Face system dot py kholo. FaceEngine dono models load karta hai. Detect faces method frame ke actual size ko input size banata hai aur sab detected faces return karta hai. Agar koi face nahin, toh empty list.'),(A,'X, Y, width aur height se rectangle draw karenge. Important lines samajhte hain.')],['FaceDetectorYN.create(...)','setInputSize((width, height))','detect(image) → faces'],visual='terminal',code='MODELS')
scene('Aligning the face','Face alignment',
[(C,'When a person tilts their head, the pixel positions change. YuNet supplies five landmarks: two eyes, nose tip and two mouth corners. The recognizer aligns and crops the face to a standard position.'),(A,'Alignment helps us compare the same face in a more consistent form.')],
[(C,'Head tilt karne par pixel positions badalti hain. YuNet five landmarks deta hai: do aankhen, nose tip aur do mouth corners. Recognizer face ko align aur crop karke standard position mein laata hai.'),(A,'Isse consistent appearance mein comparison karna aasaan hota hai.')],['Two eyes + nose + two mouth corners','alignCrop(image, face)'],visual='landmarks')
scene('What is an embedding?','Embedding kya hai?',
[(C,'A neural network converts the aligned face into a vector. Individual numbers are learned features, not necessarily the nose length or eye spacing. Images of the same person tend to have similar vectors.'),(A,'So a face becomes mathematics.'),(C,'The feature method extracts the vector. Flatten makes it one-dimensional. We compare the complete representation, never just the illustrative three values.')],
[(C,'Neural network aligned face ko vector mein badalta hai. Har number learned feature hai; zaroori nahin ki nose length ho. Same person ki images ke vectors similar hone chahiye.'),(A,'Matlab chehra mathematics ban gaya!'),(C,'Feature method vector extract karta hai. Flatten usse one-dimensional banata hai. Sirf example ke teen numbers nahin, poora vector compare karenge.')],['Aligned face → SFace → embedding','[-0.12, 0.35, 0.08, -0.27, ...]','Illustration only; model returns full vector'],visual='embedding')
scene('Remembering a face: enrollment','Enrollment: chehra yaad rakhna',
[(A,'The vector does not contain the person’s name. How can we retrieve the name?'),(C,'We explicitly associate an ID and name with five embeddings captured from a consenting volunteer. This is enrollment. We save representations locally, not the camera video.'),(A,'Like remembering somebody after encountering them more than once.')],
[(A,'Vector mein naam toh nahin hai. Naam kaise milega?'),(C,'Consent wale person se five embeddings capture karke unhe ID aur name se associate karte hain. Isse enrollment kehte hain. Local representations save karenge, camera video nahin.'),(A,'Jaise kisi se baar baar milne par chehra yaad ho jaata hai.')],['P001 → Volunteer A → 5 embeddings','P002 → Volunteer B → 5 embeddings','Informed consent required'],visual='cards')
scene('Saving and loading JSON','JSON database save aur load',
[(C,'Each person ID is a dictionary key. The name and list of embeddings are values. Load returns an empty dictionary if no file exists. Save writes a temporary file and then replaces the old database.'),(A,'The computer remembers the people after we close and restart it.')],
[(C,'Har person ID dictionary key hai. Name aur embeddings ki list values hain. File nahin hai toh load empty dictionary deta hai. Save pehle temporary file likhta hai, phir purani database replace karta hai.'),(A,'Application band karke restart karne ke baad bhi computer yaad rakhega.')],['faces.json: { ID: {name, embeddings} }','Load → edit → save'],visual='terminal',code='DATABASE')
scene('Reusable camera and drawing functions','Camera aur drawing functions',
[(C,'Both enrollment and recognition require the webcam. We keep open camera in one reusable function. Drawing uses the detection rectangle and a label. The raw frame remains unchanged for extracting embeddings.'),(A,'So the drawing does not contaminate the model input.')],
[(C,'Enrollment aur recognition dono ko camera chahiye. Open camera ko reusable function banaya. Drawing detection rectangle aur label use karti hai. Embedding ke liye original frame unchanged rakhenge.'),(A,'Toh drawing se model input change nahin hoga.')],['open_camera(index)','draw_face(display, face, label, color)','Keep original frame for inference'],visual='terminal',code='CAMERA')
scene('Implement enrollment','Enrollment ka implementation',
[(C,'Enroll checks for duplicate IDs and asks for actual informed consent. Open camera. In the capture loop, require exactly one face and a minimum face size. The operator presses Space to capture a sample. Q cancels.'),(A,'Why not just take five consecutive frames?'),(C,'They may be almost identical. Slightly vary the posture or facial expression. Only save if all five valid samples are collected. Finally always release the camera.')],
[(C,'Enroll duplicate ID check karta hai aur informed consent confirm karta hai. Camera kholo. Loop mein ek hi clear face aur minimum size chahiye. Space se sample capture karo, Q se cancel.'),(A,'Five consecutive frames kyun nahin?'),(C,'Woh lagbhag same ho sakte hain. Thoda pose aur expression badlo. Five valid samples ke baad hi save. Finally camera hamesha release.')],['SPACE → capture a sample','5 samples → save','Q → cancel (no partial enrollment)'],visual='hook',code='ENROLL')
scene('Cosine similarity','Cosine similarity',
[(C,'Imagine two arrows. Their cosine similarity is the dot product divided by the product of their lengths. Near one indicates vectors pointing in similar directions. NumPy calculates it directly.'),(A,'It is not a probability or percentage of identity.'),(C,'Correct. Handle a zero or invalid norm, and then return a score.')],
[(C,'Do arrows imagine karo. Cosine similarity dot product ko dono lengths ke product se divide karna hai. One ke kareeb score matlab directions similar. NumPy se direct calculate karenge.'),(A,'Yeh identity ki probability ya percentage nahin hai.'),(C,'Sahi. Zero ya invalid norm handle karte hain, phir score return.')],['cos(A,B) = dot(A,B) / (norm(A) × norm(B))','Higher similarity generally means closer vectors'],visual='vectors',code='SIMILARITY')
scene('Search the database','Database mein similarity search',
[(C,'For every person compare the new embedding against all their samples. Keep that person’s best sample score. Sort scores, reject low matches, and check the gap between the best and second best person.'),(A,'If two scores are almost tied, we should say Uncertain.'),(C,'Our starting threshold is zero point five and margin zero point zero five. They are demonstration choices, not universal standards. Calibrate using separate test samples.')],
[(C,'Har person ke sab samples se new embedding compare karo. Us person ka best score rakho. Scores sort karo, low match reject karo aur best aur second best ke gap ko check karo.'),(A,'Agar dono lagbhag equal hon toh Uncertain bolo.'),(C,'Starting threshold point five aur margin point zero five hai. Yeh demo choices hain, universal standard nahin. Alag test samples se calibrate karna hai.')],['Volunteer A: 0.82','Volunteer B: 0.18','Volunteer C: 0.31','Threshold = 0.50; margin = 0.05 (demo only)'],visual='bars',code='IDENTIFY')
scene('The live recognition loop','Live recognition loop',
[(C,'Now combine everything. Load the database and open the camera. Capture frames in a loop. Find every face; for each usable face extract an embedding, identify it, draw a label and display the frame.'),(A,'What if no face is detected?'),(C,'Display No face detected. If too small, ask the person to move closer. Green is a match, red is Unknown or Uncertain. Quit with Q and release resources.')],
[(C,'Ab sab jodo. Database load karo, camera kholo. Frames loop mein capture karo. Har face detect karo; usable face ka embedding nikalo, identify karo, label draw karo aur frame dikhao.'),(A,'Agar koi face na mile?'),(C,'No face detected dikhao. Chhota face ho toh Move closer. Green match hai, red Unknown ya Uncertain. Q se exit aur camera release.')],['Read → Detect → Embed → Match → Draw → Repeat'],visual='pipeline',code='RECOGNIZE')
scene('Command line interface','Command line interface',
[(C,'The main function uses argparse to choose enrollment, recognition, listing, and deletion. The optional camera index selects another webcam. Threshold and margin can be configured in recognition.'),(A,'Deletion allows a volunteer to withdraw their stored samples.'),(C,'We will use these commands directly in the desktop terminal.')],
[(C,'Main function argparse se enrollment, recognition, list aur delete choose karta hai. Optional camera index se doosra webcam select kar sakte hain. Recognition mein threshold aur margin configure honge.'),(A,'Delete se volunteer ke stored samples hata sakte hain.'),(C,'Ab desktop terminal mein commands run karenge.')],['python face_system.py enroll P001 "Volunteer A"','python face_system.py recognize','python face_system.py list','python face_system.py delete P001'],visual='terminal',code='MAIN')
scene('Enroll volunteer A — live recording','Volunteer A enrollment — live recording',
[(C,'Switch to the actual desktop recording. Run enrollment for volunteer A. Confirm consent only after receiving it. One consenting adult sits in front of the camera.'),(A,'Capture five samples with slight changes in angle and expression. Do not reveal the vector values publicly or film anyone without permission.'),(C,'When all five are captured, the terminal should report enrollment complete.')],
[(C,'Ab actual desktop recording par switch. Volunteer A ka enrollment run karo. Informed consent milne ke baad hi confirm karo. Ek consenting adult camera ke saamne baithe.'),(A,'Angle aur expression thoda badal kar five samples capture karo. Vector publicly reveal nahin karna, bina permission kisi ko film nahin karna.'),(C,'Five samples ke baad terminal Enrollment complete dikhana chahiye.')],['python face_system.py enroll P001 "Volunteer A"','Capture 1 → 2 → 3 → 4 → 5','RECORD ACTUAL WEBCAM HERE'],visual='hook',live=True)
scene('Enroll another person','Doosra person enroll karein',
[(C,'Enroll volunteer B with a different ID using the same procedure. If another consenting adult is available, enroll volunteer C. Run list to confirm the saved IDs and sample counts.'),(A,'Close and restart the application. The stored identities should still be in the database.')],
[(C,'Volunteer B ko alag ID se same procedure se enroll karo. Ek aur consenting adult ho toh volunteer C. List command se saved IDs aur sample counts confirm karo.'),(A,'Application close aur restart karo. Identities database mein honi chahiye.')],['python face_system.py enroll P002 "Volunteer B"','python face_system.py list','RECORD ACTUAL WEBCAM HERE'],visual='terminal',live=True)
scene('Moment of truth — live recognition','Ab asli recognition test',
[(A,'We began with a question. Will the whole system work?'),(C,'Run python face system dot py recognize. Show volunteer A on the actual webcam. The name should follow the face wherever the detection succeeds. Then volunteer B takes the same position.'),(A,'If we see both registered names correctly, the pipeline is working in these tested conditions. If not, diagnose the problem instead of simulating success.')],
[(A,'Humne ek sawaal se shuru kiya tha. Kya system sach mein chalega?'),(C,'Python face system dot py recognize run karo. Actual webcam mein volunteer A ko dikhao. Detection sahi ho toh naam face ke saath move hona chahiye. Phir volunteer B aaye.'),(A,'Dono sahi names aaye toh tested conditions mein pipeline chal rahi hai. Nahin toh problem diagnose karo, success simulate nahin.')],['python face_system.py recognize','Expected: Volunteer A → Volunteer B','RECORD ACTUAL WEBCAM HERE'],visual='hook',live=True)
scene('Unknown face test','Unknown face test',
[(C,'Ask an unenrolled consenting adult to enter the frame. The system should display Unknown or Uncertain rather than assigning a known name.'),(A,'This is as important as recognizing the right person.'),(C,'If a false match happens, keep the result honest. Check lighting, samples, threshold and test performance on new data.')],
[(C,'Ek unenrolled consenting adult ko frame mein aane ko kaho. System ko registered name ke badle Unknown ya Uncertain dikhana chahiye.'),(A,'Yeh sahi person ko pehchanne jitna hi important hai.'),(C,'False match ho toh result honestly dikhao. Lighting, samples, threshold aur nayi test data par performance check karo.')],['Expected: Unknown or Uncertain','Never force the closest name','RECORD ACTUAL WEBCAM HERE'],visual='unknown',live=True)
scene('Multiple people at once','Ek saath multiple faces',
[(A,'Can it recognize multiple faces simultaneously?'),(C,'Yes, our loop attempts to process each detected face separately. Put volunteers A and B together, then let an unenrolled consenting adult join. Check that each label belongs to the correct face.')],
[(A,'Kya ek saath multiple faces pehchan sakta hai?'),(C,'Haan, loop har detected face alag process karta hai. Volunteers A aur B saath khade hon, phir unenrolled consenting adult join kare. Check karo har label sahi face par hai.')],['Expected: A | B | Unknown','Each detection processed independently','RECORD ACTUAL WEBCAM HERE'],visual='multi',live=True)
scene('Test changing conditions','Different conditions mein testing',
[(C,'Test a slight tilt, glasses, distance, empty frame, restart, and Q exit. Record what really happens, including any failures. Use independent samples, and never claim perfect accuracy.'),(A,'A program that worked once is not automatically a reliable system.')],
[(C,'Slight tilt, chashma, distance, empty frame, restart aur Q exit test karo. Jo sach mein hua wahi record karo, failures bhi. Independent samples use karo, perfect accuracy claim mat karo.'),(A,'Ek baar chalna reliability ka proof nahin hai.')],['Known / unknown / multiple faces','Angle / glasses / lighting / distance','Restart / empty frame / Q'],visual='cards',live=True)
scene('Limitations and responsible use','Limitations aur responsible use',
[(A,'Does our system recognize every person perfectly?'),(C,'No. Similar faces, lighting, angle and occlusion can cause errors. It does not distinguish a real person from a photograph; liveness requires additional work. Facial embeddings are sensitive biometric data. Our local unencrypted JSON is educational, not a secure production database.'),(A,'Use informed consent and a manual alternative. Delete data when the volunteer withdraws consent.')],
[(A,'Kya system har person ko perfectly pehchanega?'),(C,'Nahin. Similar faces, lighting, angle aur covered face errors de sakte hain. Photo aur live person ka difference yeh system nahin karta; liveness alag kaam hai. Embeddings sensitive biometric data hain. Local unencrypted JSON educational hai, production secure storage nahin.'),(A,'Informed consent aur manual alternative rakho. Consent withdraw ho toh data delete karo.')],['Not 100% accurate • no liveness detection','Local JSON is unencrypted','Consent • delete • manual alternative'],visual='cards')
scene('What we created','Humne kya banaya?',
[(C,'From a plain webcam and Python, we created a local recognition pipeline. The detector locates the faces, the recognizer extracts numerical vectors, the database stores representations and the comparison function evaluates matches.'),(A,'And Unknown is also a meaningful answer.')],
[(C,'Simple webcam aur Python se local recognition pipeline banayi. Detector face dhoondhta hai, recognizer numerical vectors nikaalta hai, database representations store karta hai aur comparison function match evaluate karta hai.'),(A,'Unknown bhi meaningful answer hai.')],['Camera → Detection → Embedding → Search → Decision'],visual='pipeline')
scene('Next project: attendance','Agla project: attendance management',
[(A,'Can we use this engine to take attendance in a classroom?'),(C,'We can design an opt-in attendance project with enrollment and attendance management interfaces, protected data, human review and a manual alternative. The next video can add a Tkinter desktop interface and Windows packaging.')],
[(A,'Kya classroom mein attendance ke liye use kar sakte hain?'),(C,'Opt-in attendance project design kar sakte hain: enrollment aur attendance management interfaces, protected data, human review aur manual alternative. Agle video mein Tkinter GUI aur Windows packaging add kar sakte hain.')],['Enrollment management','Attendance management + human review','Future project — not included here'],visual='cards')
scene('Final message — live webcam','Final message — asli webcam',
[(C,'Good morning, Anita!'),(A,'And now we have built a computer program that attempts to recognize faces too.'),(C,'We began by observing a natural ability, asking questions, understanding the problem, modeling it mathematically, designing and implementing software, and then testing it.'),(A,'That is learning programming through problem solving. See you next time!'),(C,'End with the real webcam recognition footage after successful testing. Namashkar!')],
[(C,'Good morning, Anita!'),(A,'Ab humne ek computer program bhi banaya jo faces pehchanne ki koshish karta hai.'),(C,'Humne natural ability observe ki, sawaal poochha, problem samjhi, mathematical model banaya, software design aur implement kiya aur phir test kiya.'),(A,'Yahi hai problem solving se programming seekhna. Phir milenge!'),(C,'Successful testing ke baad asli webcam recognition footage se video end karo. Namashkar!')],['Observe → Question → Understand → Model','Design → Implement → Test','FINAL CUT: ACTUAL WORKING WEBCAM'],visual='hook',live=True)

# Diagram assets: original educational schematic artwork, embedded as data URIs.
def t(x,y,s,size=34,fill='#f4f7fb',weight='normal',anchor='start',font='Arial'):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill='#162b45',stroke='none',r=16,sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x,y,X,Y,color='#72d6cb',sw=3): return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{color}" stroke-width="{sw}"/>'
def circle(x,y,r,fill='#38c9be'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
def face(x,y,s=1,mark=False,glasses=False,label=None,color='#41d7a8'):
    q=f'<g transform="translate({x} {y}) scale({s})">'+f'<ellipse cx="0" cy="0" rx="75" ry="101" fill="#cf9c78" stroke="#f6c9a9" stroke-width="3"/>'
    q+='<path d="M-73 -36 Q-85 -110 0 -110 Q80 -110 73 -36 Q35 -76 0 -67 Q-47 -70 -73 -36" fill="#352c42"/>'
    q+=circle(-30,-10,7,'#2b2130')+circle(30,-10,7,'#2b2130')+'<path d="M0 -3 L-9 30 L9 30 M-26 51 Q0 67 26 51" stroke="#8a533c" stroke-width="4" fill="none"/>'
    if glasses: q+=rect(-53,-31,46,38,'none','#1a2130',7,5)+rect(7,-31,46,38,'none','#1a2130',7,5)+line(-7,-13,7,-13,'#1a2130',4)
    if mark:
        q+=line(-30,-10,30,-10,'#0bffd0',2)+line(-75,12,75,12,'#0bffd0',2)
        for X,Y in [(-30,-10),(30,-10),(0,30),(-26,51),(26,51)]:q+=circle(X,Y,5,'#0bffd0')
    if label: q+=rect(-91,-119,182,239,'none',color,5,4)+rect(-91,123,182,37,color,r=3)+t(0,150,label,19,'#0a1728','bold','middle')
    return q+'</g>'
def svg(title,lines,kind='cards',code=None,live=False):
    q='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">'+rect(0,0,1280,720,'#0d1b2f',r=0)+rect(0,0,1280,7,'#35d1c2',r=0)+t(45,43,'LEARN WITH CHAMPAK  /  FACE RECOGNITION',20,'#72d6cb','bold')+t(45,94,title,42,'#f4f7fb','bold')
    if code is not None:
        q+=rect(44,118,1192,566,'#101827','#40536d',12)
        for i,l in enumerate(code):
            size=min(22, int(1090 / max(1, len(l)) / .62))
            q+=t(68,154+i*29,str(i+1),20,'#7290ad',font='monospace')+t(116,154+i*29,l,max(14,size),'#e6f2ff',font='monospace')
    elif kind in ('hook','unknown','multi'):
        q+=rect(42,122,700,405,'#20394f','#678399',20)+rect(61,143,662,347,'#101e2d',r=13)+circle(392,132,4,'#47dfbf')
        if kind=='multi':
            for x,l,c in [(170,'A','#40d6a7'),(390,'B','#40d6a7'),(610,'Unknown','#f6a67d')]:q+=face(x,306,.83,label=l,color=c)
        else:q+=face(390,302,1.05,label='Unknown' if kind=='unknown' else 'Volunteer A',color='#f6a67d' if kind=='unknown' else '#40d6a7')
        q+=t(390,512,'ILLUSTRATION — NOT LIVE CAMERA OUTPUT',17,'#a7c0d3','bold','middle')
        for i,l in enumerate(lines):
            for j,k in enumerate(textwrap.wrap(l,24)):
                q+=t(780,170+i*104+j*30,k,25,'#f2f6ff','bold')
    elif kind in ('faces','landmarks','scale','embedding'):
        if kind=='scale':q+=face(240,330,.85,True)+face(566,320,1.38,True)
        elif kind=='embedding':
            q+=face(230,310,1.25,True)+t(400,310,'→',60,'#72d6cb')+rect(490,255,210,100,'#28536b')+t(595,314,'SFace',34,'#fff','bold','middle')
        else:q+=face(220,315,1.4,mark=kind=='landmarks')+face(553,315,1.4,glasses=True,mark=kind=='landmarks')
        for i,l in enumerate(lines):
            for j,k in enumerate(textwrap.wrap(l,29)):
                q+=t(765,180+i*105+j*29,k,25,'#f2f6ff','bold')
    elif kind=='pixels':
        for y in range(8):
            for x in range(8):q+=rect(70+x*49,142+y*49,47,47,f'#{min(255,60+x*23):02x}{min(255,40+y*26):02x}{90+(x+y)*7:02x}',r=0)
        for i,l in enumerate(lines):q+=t(575,220+i*99,l,31,'#f2f6ff','bold')
    elif kind=='vectors':
        q+=line(120,480,430,186,'#41d7a8',8)+line(120,480,478,221,'#f4ac67',8)+circle(430,186,9,'#41d7a8')+circle(478,221,9,'#f4ac67')+t(435,169,'A',35,'#41d7a8','bold')+t(490,210,'B',35,'#f4ac67','bold')
        for i,l in enumerate(lines):
            for j,k in enumerate(textwrap.wrap(l,30)):q+=t(575,210+i*135+j*37,k,30,'#f2f6ff','bold')
    else:
        y=145
        for i,l in enumerate(lines):
            chunks=textwrap.wrap(l,63 if kind=='terminal' else 53) or ['']
            h=52+34*len(chunks)
            q+=rect(47,y,1186,h,'#142c43','#33566a',12)
            for j,k in enumerate(chunks):q+=t(77,y+43+j*34,k,31 if kind!='terminal' else 28,'#e5f8ff', 'normal',font='monospace' if kind=='terminal' else 'Arial')
            y+=h+16
    if live:q+=rect(44,650,1192,42,'#7f382c',r=6)+t(640,678,'PRODUCTION CUE: INSERT REAL DESKTOP / WEBCAM RECORDING',23,'#fff','bold','middle')
    return q+'</svg>'
def asset(s): return 'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()

def code_sections():
    raw=(ROOT/'face_system.py').read_text().splitlines()
    sections={}; key='IMPORTS'
    for l in raw:
        m=re.fullmatch(r'# --- (\w+) ---',l)
        if m: key=m.group(1);continue
        sections.setdefault(key,[]).append(l)
    sections['camera_test.py']=(ROOT/'camera_test.py').read_text().splitlines()
    for key,lines in sections.items():
        while lines and not lines[-1].strip():lines.pop()
    return sections
CODE=code_sections()

def make(lang):
    en=lang=='english'; langcode='en-IN' if en else 'hi-IN'; assets={}; scenes=[]; script=[]
    for idx,s in enumerate(S,1):
        title=s['title' if en else 'hi_title']; dialogue=s['en' if en else 'hi']; lines=s['lines' if en else 'hi_lines']; aid=f'fr-{idx:02d}-concept'
        assets[aid]=asset(svg(title,lines,s['visual'],live=s['live']))
        actions=[{'action':'clearMaterial'},{'action':'camera','target':'wide','duration':.4}]
        def show(aid,heading,hold=3):
            actions.extend([{'action':'showMaterial','kind':'image','target':'screen','asset':aid,'title':heading,'fullScreen':False},{'action':'wait','duration':1.2},{'action':'showMaterial','kind':'image','target':'screen','asset':aid,'title':heading,'fullScreen':True},{'action':'camera','target':'screenClose','duration':.4},{'action':'wait','duration':hold},{'action':'clearMaterial'},{'action':'camera','target':'wide','duration':.4}])
        def speak(who,words,style):
            # Keep both characters visible before speaking; automatic full-screen visual clears first.
            actions.extend([{'action':'camera','target':'wide','duration':.3},{'action':'speak','speaker':who,'segments':[{'speaker':who,'text':words,'style':style,'gesture':'explain' if who==C else 'emphasis','voice':'Microsoft Ravi' if who==C else 'Microsoft Neerja','rate':.92 if who==C else .98,'pitch':1.0 if who==C else 1.06,'volume':.95,'pauseAfter':.35}]},{'action':'wait','duration':.4}])
        # Opening objectives spoken before the illustrative hook, all other concepts after question/dialogue.
        for j,(who,words) in enumerate(dialogue):
            speak(who,words,'question' if words.endswith('?') else ('emphasis' if j==len(dialogue)-1 else 'explain'))
            if j==0: show(aid,title,5 if idx==1 else 3.3)
        if s['code']:
            keys=['IMPORTS',s['code']] if s['code']=='MODELS' else [s['code']]
            for k in keys:
                rows=CODE[k]
                for page,start in enumerate(range(0,len(rows),17),1):
                    sub=rows[start:start+17]; ca=f'fr-{idx:02d}-{k.lower().replace(".","-")}-{page:02d}'
                    heading=f'{k} — code {page}'
                    assets[ca]=asset(svg(heading,[],code=sub));show(ca,heading,max(8,len(sub)*.55))
        scenes.append({'id':f'face-recognition-{idx:02d}','title':title,'type':'lesson','actions':actions})
        script.append(f'## Scene {idx:02d}: {title}\n'+ '\n'.join(f'**{who.title()}:** {words}' for who,words in dialogue)+'\n\nVisual: '+ ' | '.join(lines)+ ('\n\nLIVE RECORDING: insert actual desktop/webcam footage at this scene.' if s['live'] else '')+ ('\n\nShow complete code section: '+str(s['code']) if s['code'] else ''))
    proj={'format':'lwc-classroom-project','version':1,'project':{'title':'From Zero to Webcam Face Recognition — '+lang.title(),'channel':'Learn With Champak','website':'https://www.learnwithchampak.live/','language':langcode,'cast':['champuter','anita'],'audience':'Beginners; Python and computer vision'},'classroom':{'audience':False,'anita':True,'livingMotion':True,'ambientSound':False},'teacher':{'character':'champuter','initialPosition':'whiteboard','renderRotation':True,'writingCamera':False},'director':{'enabled':False,'speakerFocus':True},'branding':{'enabled':False,'intro':False,'outro':False},'speechProfile':{'lang':langcode,'rate':.94,'pitch':1,'volume':.95,'lead':.12,'hold':.15},'voiceStudio':{'mode':'en' if en else 'hi','strict':False},'scenes':scenes,'export':{'orientation':'landscape','width':1280,'height':720},'assets':assets}
    filename=ROOT/'classroom2'/f'face-recognition-zero-to-webcam-{lang}-classroom2.json'
    filename.write_text(json.dumps(proj,ensure_ascii=False,indent=2),encoding='utf-8')
    (ROOT/'classroom2'/f'screenplay-{lang}.md').write_text('# From Zero to Webcam Face Recognition\n\n'+'\n\n'.join(script),encoding='utf-8')
    print(filename.name,len(scenes),'scenes',len(assets),'embedded visuals')

if __name__=='__main__':
    for lang in ('english','hinglish'):make(lang)
