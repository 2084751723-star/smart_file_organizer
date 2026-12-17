from pathlib import Path 
from .models import FileInfo

def scan_dir (source_dir: Path) -> list[FileInfo]|None:
    items=list(source_dir.iterdir())
    files: list[FileInfo]=[]
    if not items:
        return None
    else:
        for item in items:
            if item.is_dir():
                continue
            files.append(FileInfo(path=item,size_bytes=item.stat().st_size))
        return files
