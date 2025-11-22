# Dumble_Curl_Counter - AI-Powered Dumbbell Curl Repetition Counter

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.2-red)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Pose-green)](https://developers.google.com/mediapipe/solutions/vision/pose_landmarker)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

> **Computer Vision for Fitness** 💪
> Automatically track your bicep curls using real-time pose estimation.

## Overview

The **Dumble\_Curl\_Counter** is a computer vision application that leverages **MediaPipe's Pose Estimation** to automatically count repetitions of dumbbell bicep curls in real-time. It analyzes the angle between the shoulder, elbow, and wrist joints to detect the full extension and contraction of the curl, providing users with a hands-free, accurate rep count.

### **[Watch Demo Video →](Assets/demo.mp4)**

---

## Key Features

<table>
<tr>
<td><strong>Real-Time Tracking</strong><br/>Counts repetitions instantly using video feed (webcam or file)</td>
</tr>
<tr>
<td><strong>Angle-Based Logic</strong><br/>Uses the elbow angle to accurately determine a complete curl repetition</td>
</tr>
<tr>
<td><strong>Customizable Module</strong><br/>Uses a custom `PoseDetectionModule` for clean, modular code</td>
</tr>
<tr>
<td><strong>Cross-Platform</strong><br/>Built with Python and OpenCV, running on most operating systems</td>
</tr>
</table>

---

## 🛠️ Technical Architecture

### **Core Stack**

Python 3.10 + OpenCV + MediaPipe<br>
├── **Pose Estimation:** Detects 33 human body keypoints.<br>
├── **Angle Calculation:** Determines the angle of the elbow joint (Shoulder-Elbow-Wrist).<br>
├── **Rep Counter Logic:** Increments the count by tracking the angle's transition between max (start of rep) and min (end of rep) thresholds.<br>
└── **GUI:** Uses OpenCV for video I/O and displaying the rep count overlay.



---

## 🚀 Getting Started

Follow these steps to get the project up and running on your local machine.

### **1. Prerequisites**

* Python 3.10 installed.
* Basic understanding of command-line interface.

### **2. Installation**

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/Peeyush1-lab/Dumble_Curl_Counter.git](https://github.com/Peeyush1-lab/Dumble_Curl_Counter.git)
    cd Dumble_Curl_Counter
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### **3. Usage**

The script can use a pre-recorded video file or your live webcam feed.

1.  **Using a Video File (Default):**
    The main script is configured to use the video at `"Assets/test.webm"`.
    ```bash
    python DumbleCurlCounter.py
    ```

2.  **Using Live Webcam Feed:**
    To use your webcam, pass the camera index as an argument.

    * **Default Camera:** Use `0` for the default, built-in webcam.
        ```bash
        python DumbleCurlCounter.py --source 0
        ```
    * **External Camera:** If you have an external USB camera, try `1`, `2`, and so on.
        ```bash
        python DumbleCurlCounter.py --source 1
        ```

### **4. Exiting the Application**

To stop the video stream and exit the application, simply press the **`q`** key while the OpenCV window is active.

---

## 📂 Folder Structure

#### The final structure:
```
Dumble_Curl_Counter/
├── Module/
│ └── PoseDetectionModule.py <-- The reusable pose detection class
├── Assets/
│ └── image.png
│ └── test.webm
│ └── demo.mp4
├── DumbleCurlCounter.py <-- Main execution script
├── README.md
├── requirements.txt
└── LICENSE
```


---

## 🤝 Contribution

Contributions are welcome! Please feel free to open an issue or submit a pull request.

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

<div align="center">
  Built with Python and Computer Vision 🤖
</div>