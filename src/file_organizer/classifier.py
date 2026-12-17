from pathlib import Path
from .models import FileInfo
file_types={
    "Images"   :{".jpg",".jpeg",".png",".gif",".webp",".bmp"},
    "Documents":{".doc",".docx",".pdf",".txt",".ppt",".pptx"},
    "Videos"   :{".mp4",".avi",".mov",".mkv"},
    "Audio"    :{".mp3",".wav",".flac"},
    "Archives" :{".zip",".rar",".7z",".gz"},
    "Code"     :{".py",".c",".java",".cpp",".h",".js",".html",".css"},
    "Data"     :{".xlsx",".xls",".csv",".json",".xml"}
}
def catagory(file:FileInfo):
    for file_type in file_types.keys():
        if file.path.suffix().lower() in file_types.get(file_type):
            return file_type
    return "Other"

