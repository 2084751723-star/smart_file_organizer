from pathlib import Path
from .models import FileInfo
from .scanner import scan_dir
from .classifier import catagory,file_types
import shutil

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
                else:
                    raise OSError("目标目录中存在此文件的同名文件，跳过复制")
            except OSError as e:
                self.files_fail_moved.append(file)
            else:
                self.files_moved.append(file)


class Cli:
    source_dir: Path
    destination_dir: Path
    organizer:Organizer
    source_files: list[FileInfo]
    def print_main_menu(self):
        print('''╭──────────────────────────────────────────────────────╮
│                                                      │
│             SMART FILE ORGANIZER                     │
│             智能文件整理工具  v1.0.0                 │
│                                                      │
╰──────────────────────────────────────────────────────╯''')
    def set_source_dir(self):
        while True:
            source_dir=Path(input("请输入源目录绝对路径:"))
            if source_dir.exists():
                if source_dir.is_dir():
                    files: list[FileInfo]=scan_dir(source_dir=source_dir)
                    if files:
                        self.source_dir=source_dir
                        self.source_files=files
                        print("源目录设置成功，请不要移动或删除源目录！")
                        break
                    else:
                        print("源目录为空，请重新输入！")                
                else:
                    print("目标路径不是目录，请重新输入！")
            else:
                print("该路径不存在，请重新输入！")
    def set_destination_dir(self):
        while True:
            destination=Path(input("请输入目标目录绝对路径（若不存在则自动创建）："))
            try:
                destination.mkdir(parents=True,exist_ok=True)
            except OSError as e:
                print("目录创建失败:",e)
            else:
                self.destination_dir=destination
                print("目标目录创建成功或已经存在")
                break
    def create_organizer(self):
        self.organizer=Organizer(source_dir=self.source_dir,destination_dir=self.destination_dir,source_files=self.source_files)
    def print_main_menu2(self):
        file_num=len(self.source_files)
        sum_size=0
        for file in self.source_files:
            sum_size+=file.size_bytes
        print(f"[2/4]扫描文件……\n共发现 {file_num} 个文件，占用空间 {sum_size} 字节")
        print("[3/4]整理方案预览")
        self.organizer.set_files_can_move()
        self.organizer.set_files_cannot_move()
        files_can_move=self.organizer.files_can_move
        files_cannot_move=self.organizer.files_cannot_move
        print("="*50)
        self.organizer.print_view_actions(files_can_move=files_can_move,files_cannot_move=files_cannot_move)
        print(f'''  ┌─────────────────────────────────────────────┐
  │ 预计移动{len(files_can_move):^5}个文件，跳过{len(files_cannot_move):^5}个冲突文件    │
  │ 所有同名文件均会保留，不会覆盖已有文件。    │
  └─────────────────────────────────────────────┘''')
    def copy_files(self):
        confirm: bool=False
        while True:
            choice=input("确认执行整理？(默认N)[y/N]:").strip().lower()
            if choice=="y":
                self.organizer.create_destination_dirs()
                confirm=True
                break
            elif choice=="n" or (not choice):
                break
            else:
                print("输入有误，请重新输入！")
        if confirm==False:
            print("用户已取消执行！")
            return
        else:
            print("[4/4]正在整理文件……")
            self.organizer.copy_files()
            print("整理完成！\n整理结果:")
            print(f"已扫描文件：{len(self.organizer.source_files)}\n移动成功：{len(self.organizer.files_moved)}\n移动失败：{len(self.organizer.files_fail_moved)}\n存在同名文件跳过移动：{len(self.organizer.files_cannot_move)}")
            return
        

