from pathlib import Path
from yt_dlp import YoutubeDL
def Download():
    print("=" * 50)
    print("        YouTube Video Downloader")
    print("=" * 50)

    url = input("Enter Video URL: ").strip()
    quality_of_video = input("""
    Choose Quality:
    1 - 360p
    2 - 720p 
    3 - 1080p
    4 - 1440p
    5 - 2160.4K
    Choose Number of Quality You Wante it : """).strip()
    # quality_of_video = input("Enter number of choice : ").strip()

    folder = input("Enter Download Folder: ").strip()
    Qualitys = {
        '1' : "bestvideo[height<=360]+bestaudio/best[height<=360]" , 
        '2' : "bestvideo[height<=720]+bestaudio/best[height<=720]" , 
        '3' : "bestvideo[height<=1080]+bestaudio/best[height<=1080]" , 
        '4' : "bestvideo[height<=1440]+bestaudio/best[height<=1440]" , 
        '5' : "bestvideo+bestaudio/best" 
    }
    if folder == "":
        folder = "/home/mahmoud/Downloads/Videos"

    Path(folder).mkdir(parents=True, exist_ok=True)

    print(f"\nDownloading Video as {Qualitys[quality_of_video]}\n")

    if quality_of_video in Qualitys:
        options = {
            "format": Qualitys[quality_of_video],
            "merge_output_format": "mp4",
            "outtmpl": str(Path(folder) / "%(title)s.%(ext)s"),
            "remote_components":{"ejs":"github"}}
        
    else:
        print('Please choice correct number of quality')

    try:
        with YoutubeDL(options) as ydl: 
            ydl.download([url])

        print("\nDownload Completed Successfully!")

    except Exception as error:
        print("\nError:", error)

# CLI 

# Hello Every Body
Download()