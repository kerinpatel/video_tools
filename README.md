# 🎬 Python Video Tools

A simple Python-based video utility that allows you to **trim videos and split long videos into smaller parts** without losing the original video quality.

This project uses FFmpeg to process videos efficiently without re-encoding.

## ✨ Features

- **Video Trimmer (`tri.py`)**
  - Trim videos using custom start and end timestamps.
  - Supports the original video format.
  - Fast trimming without re-encoding.
  - Automatically generates the output filename.

- **Video Splitter (`sy.py`)**
  - Split long videos into smaller parts.
  - Default splitting duration of 30 minutes.
  - Automatically creates a separate output folder.
  - Preserves original video and audio quality through stream copying.
  - Automatically numbers output video parts.

## 🛠️ Technologies Used

- Python 3
- FFmpeg
- FFmpeg-Python

## 📁 Project Structure

```text
Python-Video-Tools/
│
├── tri.py          # Video Trimmer
├── sy.py           # Video Splitter
└── README.md       # Project Documentation
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/Python-Video-Tools.git
```

**2. Navigate to the project directory**

```bash
cd Python-Video-Tools
```

**3. Install the required Python package**

```bash
pip install ffmpeg-python
```

**4. Install FFmpeg**

Download and install FFmpeg from:

https://ffmpeg.org/download.html

Make sure FFmpeg is added to your system PATH.

## 🚀 Usage

### 1. Video Trimmer

Run the following command:

```bash
python tri.py "video.webm"
```

Enter the starting and ending timestamps when prompted.

Example:

```text
Enter start time (HH:MM:SS): 00:05:00
Enter end time (HH:MM:SS): 00:15:00
```

The trimmed video will be saved as:

```text
video_cut.webm
```

### 2. Video Splitter

Run:

```bash
python sy.py "video.webm"
```

The video will automatically be divided into 30-minute parts.

Output structure:

```text
video_splits/
│
├── video_part01.webm
├── video_part02.webm
├── video_part03.webm
└── ...
```

## 📌 Important Notes

- FFmpeg must be installed and accessible through your system PATH.
- The video splitter uses a default splitting duration of 30 minutes.
- Both scripts use stream copying to avoid re-encoding and preserve quality.
- Exact cut positions may vary depending on video keyframes and stream timestamps.
- The original video file remains unchanged.

## 🎯 Purpose

This project was created to make basic video editing tasks easier using Python and FFmpeg. It provides a simple command-line solution for trimming videos and splitting large video files efficiently.

## 👨‍💻 Author

**Kerin Patel**

---

⭐ If you find this project useful, consider giving it a star!
