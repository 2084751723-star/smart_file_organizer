from pathlib import Path
from .models import FileInfo
from .scanner import scan_dir
from .classifier import catagory,file_types
import shutil

class Organizer:
    def __init__ (self,source_dir: Path,destination_dir: Path):
        self.source_dir=source_dir
        self.source_files: list[FileInfo]=scan_dir(self.source_dir)
        self.destination_dir=destination_dir
    def create_destination_dirs(self):
        for source_file in self.source_files:
            (self.destination_dir/catagory(source_file)).mkdir(parents=True,exist_ok=True)
    def is_destination_file_exist(self,source_file: FileInfo)->bool:
        return (self.destination_dir/catagory(source_file)/source_file.path.name).exists()
    def files_can_move(self) -> list[FileInfo]:
        files: list[FileInfo]=[]
        for source_file in self.source_files:
            if not self.is_destination_file_exist(source_file=source_file):
                files.append(source_file)
        return files
    def files_cannot_move(self) -> list[FileInfo]:
        files: list[FileInfo]=[]
        for source_file in self.source_files:
            if self.is_destination_file_exist(source_file=source_file):
                files.append(source_file)
        return files
    def print_view_actions(self):
        print("可移动文件：")
        for file in self.files_can_move():
            print(file.path.name)
        print("目标目录已存在同名文件，无法移动：")
        for file in self.files_cannot_move():
            print(file.path.name)
    def copy_files(self):
        for file in self.files_can_move():
            source=file.path
            destination=self.destination_dir/catagory(file)/file.path.name
            shutil.copy2(source,destination)
    

if __name__=="__main__":
    o=Organizer(Path("E:/编程"),Path("E:/西北工业大学/新建文件夹"))
    o.create_destination_dirs()
    o.print_view_actions()
    o.copy_files()
