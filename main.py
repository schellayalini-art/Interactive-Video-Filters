
import cv2
import mediapipe as mp
import numpy as np
import math
import random
import time

# =====================================
# SETTINGS
# =====================================

WIDTH = 1280
HEIGHT = 720

HEART_COOLDOWN = 0.25
FACE_COOLDOWN = 0.45

# =====================================
# MEDIAPIPE INITIALIZATION
# =====================================

mp_hands = mp.solutions.hands
mp_face = mp.solutions.face_mesh
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

face_mesh = mp_face.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# =====================================
# ANIMATION PARTICLES
# =====================================

particles = []

def spawn_particles(effect, amount=2):

    for _ in range(amount):

        particles.append({
            "x": random.randint(30, WIDTH - 30),
            "y": HEIGHT + random.randint(10, 100),
            "vx": random.uniform(-2.5, 2.5),
            "vy": random.uniform(-4.5, -2),
            "size": random.randint(15, 28),
            "life": random.randint(65, 110),
            "effect": effect
        })


# =====================================
# DRAW HEART
# =====================================

def draw_heart(frame, x, y, size):

    points = []

    for t in np.linspace(0, 2 * math.pi, 80):

        px = 16 * math.sin(t) ** 3

        py = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )

        points.append([
            int(x + px * size / 32),
            int(y - py * size / 32)
        ])

    points = np.array(points, dtype=np.int32)

    cv2.fillPoly(
        frame,
        [points],
        (180, 70, 255)
    )


# =====================================
# DRAW STAR
# =====================================

def draw_star(frame, x, y, size):

    points = []

    for i in range(10):

        angle = -math.pi / 2 + i * math.pi / 5

        radius = size if i % 2 == 0 else size * 0.45

        px = int(x + radius * math.cos(angle))
        py = int(y + radius * math.sin(angle))

        points.append([px, py])

    cv2.fillPoly(
        frame,
        [np.array(points, dtype=np.int32)],
        (0, 230, 255)
    )


# =====================================
# DRAW LAUGHING EMOJI
# =====================================

def draw_laugh(frame, x, y, size):

    cv2.circle(
        frame, (x, y), size,
        (0, 220, 255), -1
    )

    # Eyes
    cv2.circle(
        frame,
        (x - size // 3, y - size // 5),
        max(2, size // 9),
        (0, 0, 0), -1
    )

    cv2.circle(
        frame,
        (x + size // 3, y - size // 5),
        max(2, size // 9),
        (0, 0, 0), -1
    )

    # Laughing mouth
    cv2.ellipse(
        frame,
        (x, y + size // 4),
        (size // 2, size // 3),
        0, 0, 180,
        (0, 0, 0), -1
    )

    # Tears
    cv2.circle(
        frame,
        (x - size, y - size // 3),
        max(2, size // 7),
        (255, 180, 0), -1
    )

    cv2.circle(
        frame,
        (x + size, y - size // 3),
        max(2, size // 7),
        (255, 180, 0), -1
    )


# =====================================
# DRAW SPARKLE
# =====================================

def draw_sparkle(frame, x, y, size):

    cv2.line(
        frame,
        (x - size, y),
        (x + size, y),
        (255, 255, 255), 3
    )

    cv2.line(
        frame,
        (x, y - size),
        (x, y + size),
        (255, 255, 255), 3
    )


# =====================================
# UPDATE PARTICLES
# =====================================

def update_particles(frame):

    global particles

    remaining = []

    for p in particles:

        p["x"] += p["vx"]
        p["y"] += p["vy"]

        p["life"] -= 1

        x = int(p["x"])
        y = int(p["y"])
        size = p["size"]

        if p["effect"] == "heart":
            draw_heart(frame, x, y, size)

        elif p["effect"] == "laugh":
            draw_laugh(frame, x, y, size)

        elif p["effect"] == "star":
            draw_star(frame, x, y, size)

        elif p["effect"] == "sparkle":
            draw_sparkle(frame, x, y, size)

        if p["life"] > 0 and y > -100:
            remaining.append(p)

    particles = remaining


# =====================================
# DISTANCE
# =====================================

def distance(a, b):

    return math.sqrt(
        (a.x - b.x) ** 2 +
        (a.y - b.y) ** 2
    )


# =====================================
# FINGER HEART DETECTION
# =====================================

def is_finger_heart(hand):

    thumb = hand.landmark[4]
    index = hand.landmark[8]
    wrist = hand.landmark[0]
    middle = hand.landmark[9]

    pinch_distance = distance(thumb, index)

    hand_scale = distance(wrist, middle)

    if hand_scale == 0:
        return False

    return pinch_distance / hand_scale < 0.35


# =====================================
# TWO-HAND HEART DETECTION
# =====================================

def is_two_hand_heart(hand_list):

    if len(hand_list) < 2:
        return False

    hand1 = hand_list[0].landmark
    hand2 = hand_list[1].landmark

    # Index fingertips should meet
    index_distance = math.sqrt(
        (hand1[8].x - hand2[8].x) ** 2 +
        (hand1[8].y - hand2[8].y) ** 2
    )

    # Thumb tips should meet
    thumb_distance = math.sqrt(
        (hand1[4].x - hand2[4].x) ** 2 +
        (hand1[4].y - hand2[4].y) ** 2
    )

    index_center_y = (
        hand1[8].y + hand2[8].y
    ) / 2

    thumb_center_y = (
        hand1[4].y + hand2[4].y
    ) / 2

    return (
        index_distance < 0.14
        and thumb_distance < 0.14
        and index_center_y < thumb_center_y
    )


# =====================================
# FACIAL EXPRESSION DETECTION
# =====================================

def detect_expression(face):

    points = face.landmark

    # Mouth landmarks
    upper_lip = points[13]
    lower_lip = points[14]

    left_corner = points[61]
    right_corner = points[291]

    # Face width
    face_width = math.sqrt(
        (points[234].x - points[454].x) ** 2 +
        (points[234].y - points[454].y) ** 2
    )

    mouth_width = math.sqrt(
        (left_corner.x - right_corner.x) ** 2 +
        (left_corner.y - right_corner.y) ** 2
    )

    mouth_height = abs(
        lower_lip.y - upper_lip.y
    )

    if mouth_width == 0 or face_width == 0:
        return None

    mouth_open = mouth_height / mouth_width

    width_ratio = mouth_width / face_width

    # Surprise
    if mouth_open > 0.60:
        return "surprise"

    # Laughing
    elif mouth_open > 0.28:
        return "laugh"

    # Approximate smile cue
    elif (
        width_ratio > 0.35
        and (left_corner.y + right_corner.y) / 2
        < (upper_lip.y + lower_lip.y) / 2 - 0.015
    ):
        return "smile"

    return None


# =====================================
# CAMERA
# =====================================

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("ERROR: Cannot open webcam.")
    hands.close()
    face_mesh.close()
    raise SystemExit

camera.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)

# =====================================
# COOLDOWNS
# =====================================

last_heart = 0
last_face = 0

status = "Show a gesture!"

# =====================================
# MAIN LOOP
# =====================================

try:

    while True:

        success, frame = camera.read()

        if not success:
            print("Camera frame could not be read.")
            break

        frame = cv2.flip(frame, 1)

        frame = cv2.resize(
            frame,
            (WIDTH, HEIGHT)
        )

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Detect hands and face
        hand_results = hands.process(rgb)
        face_results = face_mesh.process(rgb)

        now = time.time()

        # =================================
        # HAND GESTURES
        # =================================

        if hand_results.multi_hand_landmarks:

            detected_hands = hand_results.multi_hand_landmarks

            for hand in detected_hands:

                mp_draw.draw_landmarks(
                    frame,
                    hand,
                    mp_hands.HAND_CONNECTIONS
                )

            two_hand = is_two_hand_heart(detected_hands)

            finger_heart = any(
                is_finger_heart(hand)
                for hand in detected_hands
            )

            if two_hand:

                status = "TWO-HAND HEART!"

                if now - last_heart > HEART_COOLDOWN:

                    spawn_particles("heart", 5)
                    last_heart = now

            elif finger_heart:

                status = "FINGER HEART!"

                if now - last_heart > HEART_COOLDOWN:

                    spawn_particles("heart", 5)
                    last_heart = now

        # =================================
        # FACE EXPRESSIONS
        # =================================

        if face_results.multi_face_landmarks:

            face = face_results.multi_face_landmarks[0]

            expression = detect_expression(face)

            if expression == "laugh":

                status = "LAUGHING!"

                if now - last_face > FACE_COOLDOWN:

                    spawn_particles("laugh", 3)
                    last_face = now

            elif expression == "smile":

                status = "SMILING!"

                if now - last_face > FACE_COOLDOWN:

                    spawn_particles("sparkle", 4)
                    last_face = now

            elif expression == "surprise":

                status = "SURPRISED!"

                if now - last_face > FACE_COOLDOWN:

                    spawn_particles("star", 4)
                    last_face = now

        # =================================
        # PARTICLE ANIMATION
        # =================================

        update_particles(frame)

        # =================================
        # STATUS DISPLAY
        # =================================

        cv2.putText(
            frame,
            "EmotionFX",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2,
            (255, 255, 255),
            3
        )

        cv2.putText(
            frame,
            status,
            (30, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "HEART = HEARTS | LAUGH = EMOJIS | SMILE = SPARKLES",
            (30, HEIGHT - 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "ESC = EXIT",
            (30, HEIGHT - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.imshow(
            "EmotionFX - Interactive Video Filters",
            frame
        )

        key = cv2.waitKey(1) & 0xFF

        if key == 27:
            break

finally:

    camera.release()
    cv2.destroyAllWindows()

    hands.close()
    face_mesh.close()
