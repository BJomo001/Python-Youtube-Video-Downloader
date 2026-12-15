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
