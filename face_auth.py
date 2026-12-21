# import cv2
# import os

# def capture_face(voter_id):

#     cap = cv2.VideoCapture(0)

#     if not cap.isOpened():
#         print("Camera not opening ❌")
#         return None

#     frame = None

#     print("📸 Press ESC to capture")

#     while True:
#         ret, img = cap.read()

#         if not ret:
#             continue

#         frame = img
#         cv2.imshow("Capture Face", img)

#         if cv2.waitKey(1) & 0xFF == 27:
#             break

#     cap.release()
#     cv2.destroyAllWindows()

#     if frame is None:
#         print("❌ No frame")
#         return None

#     # ✅ CORRECT PATH (FINAL)
#     base_dir = os.path.dirname(os.path.abspath(__file__))
#     folder = os.path.join(base_dir, "static", "faces")

#     # ✅ CREATE ONLY IF NOT EXISTS
#     if not os.path.isdir(folder):
#         os.makedirs(folder)

#     path = os.path.join(folder, f"{voter_id}.jpg")

#     success = cv2.imwrite(path, frame)

#     if success:
#         print("✅ SAVED:", path)
#     else:
#         print("❌ SAVE FAILED")

#     return path



# 2nd new trying

import cv2
import os


def capture_face(voter_id):

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera not opening ❌")
        return None

    frame = None

    print("📸 Press ESC to capture")

    try:
        while True:

            ret, img = cap.read()

            if not ret:
                continue

            frame = img.copy()

            cv2.imshow("Capture Face", img)

            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()

    if frame is None:
        print("❌ No frame")
        return None

    base_dir = os.path.dirname(os.path.abspath(__file__))

    folder = os.path.join(
        base_dir,
        "static",
        "faces"
    )

    os.makedirs(folder, exist_ok=True)

    # Temporary image: do not overwrite registered photo yet
    path = os.path.join(
        folder,
        f"temp_{voter_id}.jpg"
    )

    success = cv2.imwrite(path, frame)

    if success:
        print("✅ TEMPORARY IMAGE SAVED:", path)
        return path

    print("❌ SAVE FAILED")

    return None