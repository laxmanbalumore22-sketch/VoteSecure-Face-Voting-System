#1one
# import os
# import cv2

# def verify_face():

#     base_dir = os.path.dirname(os.path.abspath(__file__))
#     known_faces_dir = os.path.join(base_dir, "static", "faces")

#     print("DEBUG PATH:", known_faces_dir)

#     if not os.path.isdir(known_faces_dir):
#         print("❌ Folder not found")
#         return None

#     cap = cv2.VideoCapture(0)

#     print("📸 Press ESC to verify")

#     frame = None

#     while True:
#         ret, img = cap.read()

#         if not ret:
#             continue

#         frame = img
#         cv2.imshow("Face Login", img)

#         if cv2.waitKey(1) & 0xFF == 27:
#             break

#     cap.release()
#     cv2.destroyAllWindows()

#     if frame is None:
#         print("❌ No frame")
#         return None

#     # ⚠️ TEMP LOGIC (NO AI)
#     files = os.listdir(known_faces_dir)

#     if len(files) == 0:
#         print("❌ No users")
#         return None

#     print("Available users:", files)

#     # ✅ ASK USER WHICH ID (TEMP FIX)
#     voter_id = input("Enter your voter ID to simulate match: ")

#     file_path = os.path.join(known_faces_dir, voter_id + ".jpg")

#     if os.path.exists(file_path):
#         print("✅ MATCH FOUND:", voter_id)
#         return voter_id

#     print("❌ NO MATCH")
#     return None

# # 2one run correctly
# import os
# import cv2


# def verify_face(voter_id):

#     base_dir = os.path.dirname(os.path.abspath(__file__))
#     known_faces_dir = os.path.join(base_dir, "static", "faces")

#     print("DEBUG PATH:", known_faces_dir)
#     print("SELECTED VOTER ID:", voter_id)

#     if not os.path.isdir(known_faces_dir):
#         print("❌ Face folder not found")
#         return None

#     # Check whether selected voter's registered photo exists
#     file_path = os.path.join(
#         known_faces_dir,
#         voter_id + ".jpg"
#     )

#     if not os.path.exists(file_path):
#         print("❌ Registered face not found")
#         return None

#     cap = cv2.VideoCapture(0)

#     if not cap.isOpened():
#         print("❌ Camera not opening")
#         return None

#     print("📸 Press ESC to capture")

#     frame = None

#     while True:

#         ret, img = cap.read()

#         if not ret:
#             continue

#         frame = img

#         cv2.imshow("Face Login", img)

#         if cv2.waitKey(1) & 0xFF == 27:
#             break

#     cap.release()
#     cv2.destroyAllWindows()

#     if frame is None:
#         print("❌ No frame captured")
#         return None

#     print("✅ LOGIN CHECK PASSED:", voter_id)

#     return voter_id


# 3newcheck
# import os
# import cv2


# # ---------------- MODEL PATHS ----------------

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# YUNET_MODEL = os.path.join(
#     BASE_DIR,
#     "models",
#     "face_detection_yunet_2023mar.onnx"
# )

# SFACE_MODEL = os.path.join(
#     BASE_DIR,
#     "models",
#     "face_recognition_sface_2021dec.onnx"
# )

# FACES_DIR = os.path.join(
#     BASE_DIR,
#     "static",
#     "faces"
# )

# # SFace cosine similarity threshold
# SIMILARITY_THRESHOLD = 0.363


# # ---------------- LOAD AI MODELS ----------------

# detector = cv2.FaceDetectorYN_create(
#     YUNET_MODEL,
#     "",
#     (320, 320),
#     0.8,
#     0.3,
#     5000
# )

# recognizer = cv2.FaceRecognizerSF_create(
#     SFACE_MODEL,
#     ""
# )


# # ---------------- DETECT FACE ----------------

# def detect_face(image):

#     height, width = image.shape[:2]

#     detector.setInputSize((width, height))

#     _, faces = detector.detect(image)

#     if faces is None or len(faces) == 0:
#         return None

#     # Reject images containing multiple faces
#     if len(faces) != 1:
#         return None

#     return faces[0]


# # ---------------- EXTRACT FACE FEATURES ----------------

# def extract_features(image):

#     face = detect_face(image)

#     if face is None:
#         return None

#     aligned_face = recognizer.alignCrop(image, face)

#     features = recognizer.feature(aligned_face)

#     return features


# # ---------------- VERIFY FACE ----------------

# def verify_face(voter_id):

#     voter_id = str(voter_id).strip().upper()

#     print("\n========== FACE VERIFICATION ==========")
#     print("Selected Voter ID:", voter_id)

#     # Registered photograph path
#     registered_path = os.path.join(
#         FACES_DIR,
#         voter_id + ".jpg"
#     )

#     # Check registered photograph
#     if not os.path.exists(registered_path):

#         print("❌ Registered photograph not found")

#         return None

#     # Load registered photograph
#     registered_image = cv2.imread(registered_path)

#     if registered_image is None:

#         print("❌ Cannot read registered photograph")

#         return None

#     # Extract registered face features
#     registered_features = extract_features(
#         registered_image
#     )

#     if registered_features is None:

#         print("❌ Face not detected in registered photograph")

#         return None

#     # Open camera
#     cap = cv2.VideoCapture(0)

#     if not cap.isOpened():

#         print("❌ Camera not opening")

#         return None

#     print("📸 Camera opened. Press ESC to capture.")

#     captured_frame = None

#     try:

#         while True:

#             ret, frame = cap.read()

#             if not ret:
#                 continue

#             cv2.imshow("Face Verification - Press ESC", frame)

#             if cv2.waitKey(1) & 0xFF == 27:

#                 captured_frame = frame.copy()

#                 break

#     finally:

#         cap.release()
#         cv2.destroyAllWindows()

#     if captured_frame is None:

#         print("❌ Image capture failed")

#         return None

#     # Extract live face features
#     live_features = extract_features(
#         captured_frame
#     )

#     if live_features is None:

#         print("❌ No single face detected in live image")

#         return None

#     # Compare registered and live face
#     similarity = recognizer.match(
#         registered_features,
#         live_features,
#         cv2.FaceRecognizerSF_FR_COSINE
#     )

#     print("Similarity Score:", similarity)

#     # Check similarity threshold
#     if similarity >= SIMILARITY_THRESHOLD:

#         print("✅ FACE MATCHED")
#         print("Voter ID:", voter_id)

#         return voter_id

#     else:

#         print("❌ FACE NOT MATCHED")

#         return None
    
    
    # 4th new trying
    
    
import os
import cv2


# ---------------- MODEL PATHS ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

YUNET_MODEL = os.path.join(
    BASE_DIR,
    "models",
    "face_detection_yunet_2023mar.onnx"
)

SFACE_MODEL = os.path.join(
    BASE_DIR,
    "models",
    "face_recognition_sface_2021dec.onnx"
)

FACES_DIR = os.path.join(
    BASE_DIR,
    "static",
    "faces"
)

SIMILARITY_THRESHOLD = 0.363


# ---------------- LOAD AI MODELS ----------------

detector = cv2.FaceDetectorYN_create(
    YUNET_MODEL,
    "",
    (320, 320),
    0.8,
    0.3,
    5000
)

recognizer = cv2.FaceRecognizerSF_create(
    SFACE_MODEL,
    ""
)


# ---------------- DETECT FACE ----------------

def detect_face(image):

    height, width = image.shape[:2]

    detector.setInputSize((width, height))

    _, faces = detector.detect(image)

    if faces is None or len(faces) == 0:
        return None

    if len(faces) != 1:
        return None

    return faces[0]


# ---------------- EXTRACT FEATURES ----------------

def extract_features(image):

    face = detect_face(image)

    if face is None:
        return None

    aligned_face = recognizer.alignCrop(
        image,
        face
    )

    features = recognizer.feature(aligned_face)

    return features


# ---------------- CHECK DUPLICATE FACE ----------------

def find_duplicate_face(image_path, exclude_voter_id=None):

    new_image = cv2.imread(image_path)

    if new_image is None:
        print("❌ Cannot read new image")
        return None

    new_features = extract_features(new_image)

    if new_features is None:
        print("❌ No single face detected in new image")
        return None

    os.makedirs(FACES_DIR, exist_ok=True)

    for filename in os.listdir(FACES_DIR):

        if not filename.lower().endswith(".jpg"):
            continue

        existing_id = os.path.splitext(filename)[0].upper()

        if existing_id.startswith("TEMP_"):
            continue

        if existing_id == str(exclude_voter_id or "").strip().upper():
            continue

        existing_path = os.path.join(
            FACES_DIR,
            filename
        )

        existing_image = cv2.imread(existing_path)

        if existing_image is None:
            continue

        existing_features = extract_features(existing_image)

        if existing_features is None:
            continue

        similarity = recognizer.match(
            new_features,
            existing_features,
            cv2.FaceRecognizerSF_FR_COSINE
        )

        print(
            "Comparing with:",
            existing_id,
            "Similarity:",
            similarity
        )

        if similarity >= SIMILARITY_THRESHOLD:

            print("❌ DUPLICATE FACE FOUND:", existing_id)

            return existing_id

    return None


# ---------------- VERIFY FACE LOGIN ----------------

def verify_face(voter_id):

    voter_id = str(voter_id).strip().upper()

    print("\n========== FACE VERIFICATION ==========")
    print("Selected Voter ID:", voter_id)

    registered_path = os.path.join(
        FACES_DIR,
        voter_id + ".jpg"
    )

    if not os.path.exists(registered_path):

        print("❌ Registered photograph not found")

        return None

    registered_image = cv2.imread(registered_path)

    if registered_image is None:

        print("❌ Cannot read registered photograph")

        return None

    registered_features = extract_features(
        registered_image
    )

    if registered_features is None:

        print("❌ Face not detected in registered photograph")

        return None

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():

        print("❌ Camera not opening")

        return None

    print("📸 Camera opened. Press ESC to capture.")

    captured_frame = None

    try:

        while True:

            ret, frame = cap.read()

            if not ret:
                continue

            cv2.imshow(
                "Face Verification - Press ESC",
                frame
            )

            if cv2.waitKey(1) & 0xFF == 27:

                captured_frame = frame.copy()

                break

    finally:

        cap.release()
        cv2.destroyAllWindows()

    if captured_frame is None:

        print("❌ Image capture failed")

        return None

    live_features = extract_features(
        captured_frame
    )

    if live_features is None:

        print("❌ No single face detected in live image")

        return None

    similarity = recognizer.match(
        registered_features,
        live_features,
        cv2.FaceRecognizerSF_FR_COSINE
    )

    print("Similarity Score:", similarity)

    if similarity >= SIMILARITY_THRESHOLD:

        print("✅ FACE MATCHED")
        print("Voter ID:", voter_id)

        return voter_id

    print("❌ FACE NOT MATCHED")

    return None