# 🎬 Python YouTube Video Downloader

A simple and lightweight Python application that allows users to download YouTube videos and extract audio directly using a video URL. Built with Python, FFmpeg, `Tkinter` and the powerful `yt-dlp` library.

## 📌 About the Project

The **Python YouTube Video Downloader** is a Python-based project designed to make downloading YouTube videos and extracting audio simple and straightforward.

The program prompts users to enter a YouTube video URL, choose their preferred download type (audio or video), select the desired quality, and specify where the downloaded file should be saved.

For video downloads, users can select their preferred resolution or download the best available quality. For audio downloads, users can extract audio in MP3 format and choose their preferred bitrate.

🎯 This project demonstrates Python input handling, external library integration, file management, media processing, and video downloading automation.

## ✨ Features

- 🔗 **URL Input:** Allows users to enter their desired YouTube video URL.
- 🎥 **Video Downloads:** Download videos in MP4 format.
- 🔊 **Audio Extraction:** Extract audio from YouTube videos and save it in MP3 format.
- 🎚️ **Video Quality Selection:** Choose between 360p, 480p, 720p, 1080p, or the best available quality.
- 🎵 **Audio Quality Selection:** Choose between 64, 96, 128, 192, 256, and 320 kbps.
- 📁 **Custom Download Location:** Select your preferred destination folder using a folder-selection dialog.
- 🖼️ **Thumbnail Embedding:** Automatically downloads and embeds video thumbnails into supported media files.
- 📝 **Metadata Processing:** Adds available media metadata to downloaded files.
- ⚡ **Automated Downloading:** Automatically processes and downloads the selected media.
- 🐍 **Python Powered:** Built using Python and the `yt-dlp` library.
- 💻 **Command Line Interface (CLI):** Provides a straightforward interactive command-line experience.

## 🛠️ Technologies Used

- 🐍 **Python 3** – Main programming language.
- 📦 **yt-dlp** – Python library for downloading video and audio.
- 🎞️ **FFmpeg** – Used for audio extraction, video and audio merging, and media post-processing.
- 🖥️ **Tkinter** – Provides the graphical folder-selection dialog.
- 💻 **Command Line Interface (CLI)** – Handles user interaction and download options.

## 📂 Project Structure

```text
Python-Youtube-Video-Downloader/
│
├── Download.py
├── README.md
└── LICENSE
```

## ⚙️ Getting Started

Follow these steps to set up and run the project on your local machine.

### Prerequisites

You will need:

- Python 3 installed on your computer.
- Git installed on your computer.
- FFmpeg installed and accessible from your system PATH.
- An active internet connection.
- A code editor such as Visual Studio Code (optional).

You can install FFmpeg on Windows using PowerShell or Command Prompt:

```bash
winget install Gyan.FFmpeg
```

After installation, verify that FFmpeg is available:

```bash
ffmpeg -version
```

## Installation

### 1️⃣ Clone the Repository

Open your terminal or command prompt and run:

```bash
git clone https://github.com/BJomo001/Python-Youtube-Video-Downloader.git
```

### 2️⃣ Navigate to the Project Directory

```bash
cd Python-Youtube-Video-Downloader
```

### 3️⃣ Install Dependencies

Install the required Python library:

```bash
pip install yt-dlp
```

Alternatively:

```bash
python -m pip install yt-dlp
```

**Note:** Tkinter is included with most standard Python installations. FFmpeg must be installed separately for the media post-processing features.

### 4️⃣ Run the Application

Execute the following command:

```bash
python Download.py
```

## 💻 How It Works

1. 🚀 The program starts and prompts the user to enter a YouTube video URL.
2. 🔗 The user provides the URL of the desired video.
3. 📁 A folder-selection dialog appears, allowing the user to choose where downloaded files should be saved.
4. 🎯 The user selects the preferred download type:
   - Audio (MP3)
   - Video (MP4)
5. 🎵 For audio downloads, the user selects the preferred bitrate (64–320 kbps).
6. 🎥 For video downloads, the user selects the preferred resolution (360p, 480p, 720p, 1080p, or best available).
7. 🔍 The `yt-dlp` library processes the supplied URL and retrieves the available media formats.
8. ⚙️ FFmpeg handles the required media processing, including audio extraction and video/audio merging.
9. 🖼️ The application processes available metadata and embeds the video thumbnail.
10. ✅ Once completed, the program displays the download information, including the title, uploader, duration, selected quality where applicable, and destination folder.

## 📝 Example Usage

**Run the program:**

```bash
python Download.py
```

**Example interaction:**

```text
==============================
   YOUTUBE MEDIA DOWNLOADER
==============================

Enter YouTube URL: https://www.youtube.com/watch?v=VIDEO_ID

========== DOWNLOAD TYPE ==========
1. Audio (MP3)
2. Video (MP4)

Select download type (1/2): 2

========== VIDEO QUALITY ==========
1. 360p
2. 480p
3. 720p
4. 1080p
5. Best available

Select video quality (1-5): 3

========== DOWNLOAD COMPLETE ==========
Title: Example Video
Uploader: Example Channel
Duration: 300
Thumbnail: Embedded
Saved to: Selected Download Folder
```

*Note: This is illustrative output. Actual prompts, download information, and results depend on the selected options, available media formats, and `yt-dlp` version.*

## 📚 Learning Objectives

Through this project, you will explore:

- 🐍 Python programming fundamentals.
- ⌨️ User input and handling.
- 📦 Installing and importing external Python libraries.
- 🔗 Working with URLs.
- 🎬 Video and audio downloading automation.
- ⚙️ Integrating external tools such as FFmpeg.
- 📁 File handling and directory selection.
- 🧩 Working with Python dictionaries and conditional statements.
- 🎵 Audio extraction and media format conversion.
- 📝 Processing media metadata and thumbnails.
- 🔧 Integrating third-party libraries into Python applications.

## ⚠️ Important Notes

- 📌 Ensure that Python 3 is installed on your computer.
- 🌐 An active internet connection is required.
- 📦 Make sure `yt-dlp` is installed before running the application.
- 🎞️ FFmpeg must be installed and accessible through your system PATH for audio extraction, video merging, and media post-processing.
- 🖥️ Tkinter must be available in your Python installation for the folder-selection dialog.
- 🎥 Available video resolutions depend on the source video's available formats.
- 🎵 The selected audio bitrate is a target quality setting; the final output depends on the available source audio.
- 🖼️ Thumbnail embedding and metadata processing depend on media format compatibility.
- 💾 Downloaded files are saved in the folder selected by the user.
- ❌ Cancelling the folder-selection dialog stops the download process.
- ⚠️ Invalid download types, quality selections, and URLs are rejected by the application.

## 🛡️ Legal and Ethical Use

This project is intended for educational purposes and authorized personal use.

Users are responsible for ensuring that their downloads comply with applicable copyright laws, YouTube's Terms of Service, and the permissions of the content owners.

Only download content that you own, have permission to download, or are otherwise legally permitted to access.

## 🚀 Future Improvements

Potential enhancements include:

- 📊 Adding a download progress indicator.
- 🖥️ Developing a complete graphical user interface (GUI).
- 📋 Displaying video title, duration, file size, and available formats before downloading.
- 📥 Supporting playlist downloads.
- 🔄 Adding retry mechanisms and improved error handling.
- 📜 Maintaining a download history for previously downloaded media.

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome!

To contribute:

Fork this repository.

Create a new branch for your changes.

Commit your improvements.

Push your branch to GitHub.

Open a pull request describing your changes.

## 📜 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for more information.

## 👨‍💻 Author

**BJomo001**

🐙 GitHub: [@BJomo001](https://github.com/BJomo001)

---

⭐ If you find this project useful, consider giving the repository a star!

🎬 *Code. Download. Explore.*
