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
