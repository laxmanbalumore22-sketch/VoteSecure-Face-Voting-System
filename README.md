# 🗳️ VoteSecure – Face Recognition Based Smart Voting System

VoteSecure is a web-based smart voting application that uses facial recognition technology to authenticate voters and help prevent duplicate voting. The system provides an admin dashboard to manage voters, monitor voting activity, and view election results.

## 🚀 Project Overview

Traditional voting systems can face challenges related to voter authentication, identity verification, and duplicate voting.

VoteSecure addresses these challenges through facial recognition and a centralized digital voting platform built using Python and Flask.

## ✨ Key Features

- **Admin Authentication:** Secure administrator login.
- **Voter Registration:** Register voters with their details and facial photographs.
- **Face Recognition:** Authenticate voters using facial verification.
- **Duplicate Face Detection:** Detect if an already registered face is submitted with another voter ID.
- **One-Person-One-Vote:** Prevent registered voters from voting more than once.
- **Admin Dashboard:** Display voter statistics and voting progress.
- **Voter Management:** View voter details and manage registrations.
- **Live Election Results:** Display candidate vote counts and percentages.
- **Voting Receipt:** Provide confirmation after successful voting.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS |
| Database | SQLite |
| Computer Vision | OpenCV |
| Face Detection | YuNet |
| Face Recognition | SFace |
| Machine Learning Models | ONNX |
| Development Tools | VS Code, Git, GitHub |

## 🧠 Face Recognition Workflow

1. Admin registers a voter with a unique voter ID.
2. The system captures and stores the voter's photograph.
3. YuNet detects the face in the captured image.
4. SFace generates facial features for comparison.
5. The system verifies the captured face against registered facial data.
6. If authentication succeeds and the voter has not voted, access to the voting page is granted.
7. After voting, the system records the vote and updates election statistics.

## 📂 Project Structure

```text
VoteSecure-Face-Voting-System/
│
├── app.py
├── database.py
├── face_auth.py
├── face_matcher.py
│
├── models/
│   ├── face_detection_yunet_2023mar.onnx
│   └── face_recognition_sface_2021dec.onnx
│
├── static/
│
├── templates/
│   ├── admin_dashboard.html
│   ├── admin_login.html
│   ├── login.html
│   ├── manage_voters.html
│   ├── receipt.html
│   ├── register.html
│   ├── results.html
│   ├── vote.html
│   └── voter_details.html
│
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/laxmanbalumore22-sketch/VoteSecure-Face-Voting-System.git
```

### 2. Navigate to the project directory

```bash
cd VoteSecure-Face-Voting-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install Flask opencv-python numpy
```

### 6. Configure environment variables

In PowerShell, set the following variables:

```powershell
$env:ADMIN_USERNAME = "admin"
$env:ADMIN_PASSWORD = "your_strong_password"
$env:FLASK_SECRET_KEY = "your_random_secret_key"
```

Use your own strong password and a randomly generated secret key.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🔐 Security and Privacy

- Sensitive configuration values are managed through environment variables.
- Database files and voter photographs are excluded from Git tracking.
- Voter authentication uses facial verification.
- The application includes duplicate face detection and one-vote restrictions.

**Note:** This is an academic project and prototype. It has not been certified or independently audited for use in real public elections.

## 🎯 Project Objective

The objective of VoteSecure is to demonstrate how computer vision, facial recognition, and web technologies can be integrated to develop a digital voting application with voter authentication and election management capabilities.

## 👨‍💻 Developer

**Laxman Balu More**

- GitHub: [laxmanbalumore22-sketch](https://github.com/laxmanbalumore22-sketch)
- Project Repository: [VoteSecure-Face-Voting-System](https://github.com/laxmanbalumore22-sketch/VoteSecure-Face-Voting-System)

---

⭐ If you find this project interesting, consider giving the repository a star!
