<div align="center">
  <h1>👁️ VigilEye</h1>
  <p><strong>Advanced AI-Powered Face & Drowsiness Detection System</strong></p>
  <img src="https://img.shields.io/badge/Node.js-18.x-green.svg" alt="Node.js">
  <img src="https://img.shields.io/badge/Python-3.10-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/OpenCV-4.8.x-red.svg" alt="OpenCV">
  <img src="https://img.shields.io/badge/MongoDB-Enabled-brightgreen.svg" alt="MongoDB">
</div>

<br/>

VigilEye is a full-stack, AI-powered application designed to enhance safety by detecting human facial landmarks and monitoring signs of drowsiness in real-time. Whether used for driving safety or productivity tracking, VigilEye tracks Eye Aspect Ratio (EAR) and Mouth Aspect Ratio (MAR) to alert users when fatigue is detected.

## ✨ Features

- **🧠 Real-Time Drowsiness Detection**: Uses deep learning (`dlib` and OpenCV) to monitor eye blinks and yawning.
- **👤 Face Tracking & Recognition**: Accurately detects faces and tracks facial landmarks.
- **🔒 Secure Authentication**: Full user signup/login system backed by MongoDB and `bcryptjs` password hashing.
- **🎨 Premium UI**: A stunning, modern glassmorphic dashboard built with vanilla web technologies.
- **⚡ Unified Backend**: A single Node.js Express server seamlessly coordinates web traffic and spawns Python AI processes.

## 📂 Project Structure

```text
├── public/                 # Frontend Web Assets (HTML, CSS, Images, Videos)
│   ├── assets/             # Backgrounds and sample detection videos
│   ├── lstyle.css          # Global Glassmorphic Stylesheet
│   └── DASH.html           # Main Landing Page
├── python_scripts/         # Core AI / Computer Vision logic
│   ├── Model/              # Pre-trained dlib .dat models
│   ├── basic.py            # Drowsiness detection script
│   ├── facedetect.py       # Live face detection script
│   └── new.py              # Pre-recorded video analysis script
├── server.js               # Main Express.js backend server
├── requirements.txt        # Locked Python dependencies
├── package.json            # Node.js dependencies
└── .env.example            # Template for environment variables
```

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

You will need the following installed on your system:
- **Node.js** (v18 or higher)
- **Python** (v3.9 - v3.11 recommended)
- **C++ Build Tools** (Required for compiling `dlib` on Windows)
- **MongoDB** (A local instance or a free Atlas Cluster)

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/shakthinathan/VigilEye.git
cd VigilEye
```

### 2️⃣ Install Backend Dependencies (Node.js)
Install the required packages for the Express server:
```bash
npm install
```

### 3️⃣ Install AI Dependencies (Python)
Install the required packages for the Computer Vision scripts. We highly recommend using a virtual environment:
```bash
# Optional: Create a virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```
> **Note:** The `requirements.txt` specifically locks `numpy==1.26.4` and `opencv-python==4.8.1.78` to maintain ABI compatibility with `dlib`.

### 4️⃣ Configure Environment Variables
1. Duplicate the `.env.example` file and rename it to `.env`.
2. Open `.env` and add your MongoDB connection string:
```env
PORT=3000
MONGODB_URI=mongodb+srv://<username>:<password>@cluster.mongodb.net/?retryWrites=true&w=majority
```

### 5️⃣ Run the Application
Start the server using `npm`:
```bash
npm start
```
The application will launch and be accessible at: **`http://localhost:3000`**

---

## 💡 How to Use
1. Open your browser and navigate to `http://localhost:3000`.
2. Create a new account via the **Sign Up** page.
3. Log in to access the **Control Panel**.
4. From the dashboard, choose an AI mode:
   - **Launch Detector**: Starts the live webcam drowsiness monitor.
   - **Start Tracking**: Starts standard live facial landmark detection.
   - **View History**: Analyzes a pre-recorded video file.
5. To stop any active Python detection window, press the **`q`** key on your keyboard.

## 🛡️ Fault Tolerance
The system is built with resilience in mind. If your MongoDB cluster goes offline or the connection fails, the application will automatically enter a **Bypass Mode**. This allows you to log in and test the Python detection scripts without being blocked by database timeout errors.

## 📜 License
This project is licensed under the MIT License. Feel free to fork, modify, and use it in your own projects!
