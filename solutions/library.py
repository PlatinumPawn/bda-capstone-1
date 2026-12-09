from pathlib import Path
import yt_dlp
import csv
import time
def download_video(url):
    Path("videos").mkdir(exist_ok=True)
    ydl_options = {"outtmpl": "videos/%(title)s.%(ext)s"}
    with yt_dlp.YoutubeDL(ydl_options) as ydl:
        ydl.download([url])


def read_video_urls(csv_path): 
    with open(f"{csv_path}", newline="") as file:
        reader = csv.DictReader(file)
        urls = []
        for row in reader:
            urls.append(row["url"])
            print(row["title"], row["url"])
        return urls