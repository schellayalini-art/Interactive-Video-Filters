# ❤️ EmotionFX – AI Interactive Video Filters

## 📌 Project Overview

**EmotionFX** is an interactive real-time video filter application developed using Python, OpenCV, MediaPipe, and NumPy.

The application uses a webcam to detect hand gestures and facial movements. Based on the detected gestures and facial expressions, it displays animated visual effects on the screen.

Users can make heart gestures using their hands to generate flying hearts, laugh to display laughing emojis, smile to generate sparkles, and show a surprised expression to display stars.

The main goal of this project is to create an engaging, hands-free video filter experience using computer vision.

## 🎯 Objectives

- To detect hand gestures in real time using a webcam.
- To recognize different hand gestures using MediaPipe.
- To detect facial movements using facial landmarks.
- To generate animated effects based on gestures and expressions.
- To create an interactive video filter application using computer vision.

## 🛠️ Technologies Used

- **Python:** Main programming language.
- **OpenCV:** Webcam access, image processing, and displaying visual effects.
- **MediaPipe Hands:** Hand detection and landmark tracking.
- **MediaPipe Face Mesh:** Facial landmark detection.
- **NumPy:** Mathematical operations and image processing.
- **Math:** Distance calculations and animation positioning.
- **Random:** Random particle positions, sizes, and movements.
- **Time:** Managing animation trigger intervals.

## ✨ Features

### 1. Two-Hand Heart Gesture 🫶
When the user brings both hands together to form a heart-like gesture, animated hearts fly across the screen.

### 2. Finger Heart Gesture 💗
When the user makes a finger-heart gesture using the thumb and index finger, flying heart animations appear.

### 3. Laugh Detection 😂
When the application detects a sufficiently open mouth, it triggers animated laughing emojis.

### 4. Smile Detection ✨
When a smile-like facial landmark pattern is detected, sparkling animations appear.

### 5. Surprise Detection ⭐
When the application detects a wide-open mouth, animated stars appear.

### 6. Real-Time Animation
Visual effects move continuously across the webcam screen using particle animation.

### 7. Cooldown Mechanism
A cooldown system prevents new effects from being triggered too frequently.

## 🎭 Gesture and Expression Controls

| Gesture / Expression | Visual Effect |
|---|---|
| Two-hand heart | Flying hearts ❤️ |
| Finger heart | Flying hearts 💗 |
| Laugh-like mouth movement | Laughing emojis 😂 |
| Smile-like facial movement | Sparkles ✨ |
| Surprised mouth movement | Flying stars ⭐ |
| ESC key | Exit application |

## 📂 Project Structure

```text
Interactive-Video-Filters/
│
├── main.py
├── README.md
└── requirements.txt
```

## 💻 System Requirements

- Python 3.x
- Laptop or desktop computer
- Working webcam
- Windows, Linux, or macOS
- Internet connection for installing the required libraries

## 📦 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone Interactive-Video-Filters
```

### Step 2: Navigate to the Project Folder

```bash
cd EmotionFX
```

### Step 3: Install Required Libraries

```bash
pip install opencv-python mediapipe numpy
```

### Step 4: Run the Application

```bash
python emotionfx.py
```

### Step 5: Use the Application

- Allow the application to access your webcam.
- Show a heart gesture using both hands or your fingers.
- Try smiling, laughing, or making a surprised facial expression.
- Watch the corresponding animations appear on the screen.
- Press **ESC** to exit.

## ⚙️ Working Principle

The application works through the following steps:

1. **Webcam Capture:** OpenCV captures live video from the webcam.
2. **Image Processing:** Each frame is flipped and resized for display.
3. **Hand Detection:** MediaPipe Hands detects the user's hands and identifies hand landmarks.
4. **Gesture Recognition:** The application checks landmark positions to identify two-hand heart and finger-heart gestures.
5. **Face Detection:** MediaPipe Face Mesh identifies facial landmarks.
6. **Expression Estimation:** The application uses mouth landmark distances and positions to estimate smile-like, laugh-like, and surprise-like expressions.
7. **Effect Generation:** Based on the detected gesture or expression, the application generates the corresponding particles.
8. **Animation:** OpenCV updates particle positions and draws the effects.
9. **Live Display:** The final video frame is displayed with the animated effects.

## 🧠 System Architecture

```text
             Webcam Input
                   |
                   v
          OpenCV Video Capture
                   |
                   v
            Image Processing
                   |
             +-----+-----+
             |           |
             v           v
         Hand Mesh    Face Mesh
             |           |
             v           v
       Hand Gesture   Facial Landmark
        Detection       Analysis
             |           |
             v           v
       Heart Gesture   Expression
        Recognition    Estimation
             |           |
             +-----+-----+
                   |
                   v
           Effect Selection
                   |
                   v
          Particle Animation
                   |
                   v
          OpenCV Video Output
```

## 🔍 Libraries and Their Roles

| Library | Purpose |
|---|---|
| OpenCV | Webcam capture and visual effects |
| MediaPipe Hands | Hand landmark detection |
| MediaPipe Face Mesh | Facial landmark detection |
| NumPy | Numerical and image operations |
| Math | Distance and position calculations |
| Random | Randomized particle properties |
| Time | Animation cooldown management |

## 🚀 Future Enhancements

- Add more hand gestures and facial effects.
- Add different heart colors and animation styles.
- Add animated flowers, butterflies, and balloons.
- Add custom background filters.
- Add a graphical user interface.
- Add options to enable or disable individual effects.
- Improve gesture recognition accuracy.
- Add options to capture and save filtered images or videos.
- Integrate the effects into a video-call interface.

## ⚠️ Limitations

- A working webcam is required.
- Proper lighting improves detection performance.
- Hand gestures may not be recognized accurately when fingers overlap.
- The current implementation supports a maximum of two hands.
- Facial expressions are estimated using simple landmark-based rules and may produce incorrect classifications.
- The application does not determine a person's actual emotional state.

## 👩‍💻 Author

**CHELLA PRIYA YALINI S**

## 📄 License

This project is developed for educational and demonstration purposes.

---

**EmotionFX – Express yourself, and let the animations fly! ❤️✨**
