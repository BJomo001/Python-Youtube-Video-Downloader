import yt_dlp
import tkinter as tk
from tkinter import filedialog

def download_media(url):

    # Choose download location
    root = tk.Tk()
    root.withdraw()

    download_folder = filedialog.askdirectory(
        title="Choose Download Location"
    )

    root.destroy()
    
    if not download_folder:
        print("Download cancelled. No folder selected.")
        return

    print("\n========== DOWNLOAD TYPE ==========")
    print("1. Audio (MP3)")
    print("2. Video (MP4)")

    choice = input("Select download type (1/2): ").strip()

    options = {
        "noplaylist": True,
        "quiet": False,
        "writethumbnail": True,
        "outtmpl": f"{download_folder}/%(title)s.%(ext)s",
    }

    # AUDIO
    if choice == "1":

        print("\n========== AUDIO QUALITY ==========")
        print("1. 64 kbps")
        print("2. 96 kbps")
        print("3. 128 kbps")
        print("4. 192 kbps")
        print("5. 256 kbps")
        print("6. 320 kbps")

        qualities = {
            "1": "64",
            "2": "96",
            "3": "128",
            "4": "192",
            "5": "256",
            "6": "320"
        }

        quality = input("Select audio bitrate (1-6): ").strip()

        if quality not in qualities:
            print("Invalid audio quality.")
            return

        bitrate = qualities[quality]

        options.update({
            "format": "bestaudio/best",
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": bitrate,
                },
                {
                    "key": "FFmpegMetadata",
                    "add_metadata": True,
                },
                {
                    "key": "EmbedThumbnail",
                }
            ]
        })
    
    # VIDEO
    elif choice == "2":

        print("\n========== VIDEO QUALITY ==========")
        print("1. 360p")
        print("2. 480p")
        print("3. 720p")
        print("4. 1080p")
        print("5. Best available")

        qualities = {
            "1": 360,
            "2": 480,
            "3": 720,
            "4": 1080,
            "5": None
        }

        quality = input("Select video quality (1-5): ").strip()

        if quality not in qualities:
            print("Invalid video quality.")
            return

        height = qualities[quality]

        if height:
            video_format = (
                f"bestvideo[height<={height}][ext=mp4]+"
                f"bestaudio[ext=m4a]/"
                f"best[height<={height}][ext=mp4]"
            )
        else:
            video_format = "bestvideo+bestaudio/best"

        options.update({
            "format": video_format,
            "merge_output_format": "mp4",
            "postprocessors": [
                {
                    "key": "FFmpegMetadata",
                    "add_metadata": True,
                },
                {
                    "key": "EmbedThumbnail",
                }
            ]
        })

    else:
        print("Invalid download type.")
        return

    # DOWNLOAD
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)

            if info:
                print("\n========== DOWNLOAD COMPLETE ==========")
                print("Title:", info.get("title"))
                print("Uploader:", info.get("artist") or info.get("uploader"))
                print("Duration:", info.get("duration"))

                if choice == "1":
                    print("Audio Quality:", bitrate, "kbps")

                print("Thumbnail: Embedded")
                print("Saved to:", download_folder)

    except Exception as e:
        print("\nDownload failed:", str(e))

# USER CLI PROMPT
print("==============================")
print("   YOUTUBE MEDIA DOWNLOADER")
print("==============================")

url = input("\nEnter YouTube URL: ").strip()

if url.startswith(("https://", "http://")):
    download_media(url)
else:
    print("Invalid URL.")