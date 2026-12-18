from pathlib import Path
from .models import FileInfo
from .scanner import scan_dir
from .classifier import catagory,file_types
import shutil
import logging

logger = logging.getLogger(__name__)

class Organizer:
    files_can_move: list[FileInfo]
    files_cannot_move: list[FileInfo]
    files_moved: list[FileInfo]
    files_fail_moved: list[FileInfo]
    def __init__ (self,source_dir: Path,destination_dir: Path,source_files: list[FileInfo]):
        self.source_dir=source_dir
        self.source_files: list[FileInfo]=source_files
        self.destination_dir=destination_dir
        self.files_can_move=[]
        self.files_cannot_move=[]
        self.files_moved=[]
        self.files_fail_moved=[]
    def create_destination_dirs(self):
        for source_file in self.source_files:
            if (self.destination_dir/catagory(source_file)).exists():
                continue
            else:
                logger.info("创建了目标文件夹:%s",str(self.destination_dir/catagory(source_file)))
            (self.destination_dir/catagory(source_file)).mkdir(parents=True,exist_ok=True)
            
    def is_destination_file_exist(self,source_file: FileInfo)->bool:
        return (self.destination_dir/catagory(source_file)/source_file.path.name).exists()
    def set_files_can_move(self) :
        files: list[FileInfo]=[]
        for source_file in self.source_files:
            if not self.is_destination_file_exist(source_file=source_file):
                files.append(source_file)
        self.files_can_move=files
        return 
    def set_files_cannot_move(self) :
        files: list[FileInfo]=[]
        for source_file in self.source_files:
            if self.is_destination_file_exist(source_file=source_file):
                files.append(source_file)
        self.files_cannot_move=files
        return 
    def print_view_actions(self,files_can_move: list[FileInfo],files_cannot_move: list[FileInfo]):
        print("可移动文件：")
        for file in files_can_move:
            print(file.path.name)
        print("="*50)
        print("目标目录已存在同名文件，无法移动：")
        for file in files_cannot_move:
            print(file.path.name)
    def copy_files(self):
        for file in self.files_can_move:
            source=file.path
            destination=self.destination_dir/catagory(file)/file.path.name
            try:
                if not self.is_destination_file_exist(source_file=file):
                    shutil.copy2(source,destination)
                    self.files_moved.append(file)
                    logger.info("复制成功:%s,%s",source.name,destination.name)
                else:
                    logger.warning("目标目录中存在此文件的同名文件，跳过复制:%s",source.name)
            except OSError as e:
                self.files_fail_moved.append(file)
                logger.error("复制失败:%s,%s",source.name,e)
            
               


