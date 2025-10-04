✋ Gesture-Based Screen Controller

Control your computer with hand gestures — scroll, pause, play, or lock your screen, all without touching the keyboard.

📸 Overview

Gesture-Based Screen Controller is a computer vision project built using OpenCV, cvzone, and pynput.
It allows users to interact with their system through real-time hand gestures, enabling actions like:

Scrolling up and down

Pausing or playing media

Locking the screen

Activating or deactivating gesture control

It uses AI-powered hand tracking via the cvzone HandTrackingModule (built on Google’s Mediapipe) to detect finger positions and translate them into meaningful commands.

🚀 Features

🖐️ Real-time hand gesture recognition using webcam

⬆️⬇️ Scroll up / down gestures

⏸️▶️ Pause / play actions for media control

🔒 Sleep mode to simulate screen lock

⚙️ Activation / deactivation mode to prevent unintended gestures

⏳ Cooldown mechanism to avoid repeated actions

💻 Works on Windows, macOS, and Linux

🧠 How It Works
Gesture	Description	Action
✋ (All fingers up – Right Hand)	Activate / Deactivate Controller	Toggles control mode
☝️ (Index finger up – Left Hand)	Scroll Up	Presses “Up Arrow” key
☝️ (Index finger up – Right Hand)	Scroll Down	Presses “Down Arrow” key
🤚 (All fingers up – Left Hand)	Pause	Simulates pressing “K” (e.g., for YouTube)
☝️ (Middle finger up – Either Hand)	Sleep	Simulates screen lock
✊ (No fingers up)	Play	Simulates play action

🧩 The project uses cvzone’s HandDetector to extract finger states (thumb, index, middle, ring, pinky) as tuples like (1, 0, 0, 0, 0) where 1 = finger up and 0 = finger down.

🧰 Tech Stack
Technology	Purpose
Python	Core programming language
OpenCV	Video capture and image processing
cvzone	Simplified hand-tracking and gesture detection
Mediapipe	Underlying ML model for hand landmark tracking
pynput	Simulates keyboard key presses
time / os	Handles cooldowns and system commands
🧩 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/gesture-controller.git
cd gesture-controller

2️⃣ Create a Virtual Environment (Recommended)
python -m venv venv
venv\Scripts\activate      # For Windows
source venv/bin/activate   # For macOS/Linux

3️⃣ Install Dependencies
pip install opencv-python cvzone mediapipe pynput numpy==1.26.4


⚠️ Note:
NumPy version 1.26.4 is recommended for compatibility with TensorFlow and SciPy.

▶️ Run the Project
python gesture.py


When the webcam window opens:

Use your right hand (all fingers up) to activate gesture control.

Perform gestures as defined in the table above.

Press Q anytime to quit the application.

🧩 File Structure
📂 Gesture-Based-Controller/
│
├── gesture.py               # Main script
├── requirements.txt         # Dependencies (optional)
├── README.md                # Project documentation
└── assets/                  # (Optional) Images or icons for README

🎯 Future Enhancements

🧠 Add custom gesture training using a CNN model

🎤 Integrate voice assistant for hybrid control

🪄 Add on-screen visual indicators for gesture feedback

⚡ Improve gesture stability with smoothing algorithms

📱 Extend support for controlling browser / media players automatically

📷 Demo (Optional)

Add a GIF or short video of you using gestures once you have it ready!
You can record it using OBS Studio or ShareX.

👨‍💻 Author

Gagan
🔗 Developer | Computer Vision & MERN Stack Enthusiast
📧 [YourEmail@example.com
]
🌐 [Your Portfolio or LinkedIn link]

🏷️ License

This project is licensed under the MIT License — you’re free to use, modify, and distribute it.

⭐ Support

If you like this project, please consider:

Starring ⭐ the repository

Sharing it with others

Submitting issues or suggestions on GitHub

“Technology is best when it brings humans closer — even without touch.” ✋