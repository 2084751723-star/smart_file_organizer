from .organizer import Organizer
from pathlib import Path
from .models import FileInfo
from .scanner import scan_dir
import logging
from rich.console import Console
from rich.panel import Panel

console = Console()

logger = logging.getLogger(__name__)

class Cli:
    source_dir: Path
    destination_dir: Path
    organizer:Organizer
    source_files: list[FileInfo]
    def print_main_menu(self):
        panel = Panel(
            "Smart File Organizer\n智能文件整理工具 v1.0.0",
            title="Welcome",
            border_style="cyan",
            padding=(1, 4)
        )
        console.print(panel)
        console.print("\n按回车键继续……",style="cyan")
        input()
        console.clear()
        return
    def set_source_dir(self):
        while True:
            console.print("请输入源目录绝对路径:", style="cyan")
            source_dir=Path(input())
            if not source_dir.is_absolute():
                continue
            if source_dir.exists():
                if source_dir.is_dir():
                    files: list[FileInfo]=scan_dir(source_dir=source_dir)
                    if files:
                        self.source_dir=source_dir
                        self.source_files=files
                        console.print("[bold green]源目录设置成功，[/][bold red]请不要移动或删除源目录！[/]")
                        console.print("\n按回车键继续……",style="cyan")
                        input()
                        console.clear()
                        break
                    else:
                        console.print("源目录为空，请重新输入！",style="bold red")                
                else:
                    console.print("目标路径不是目录，请重新输入！",style="bold red")
            else:
                console.print("该路径不存在，请重新输入！",style="bold red")
    def set_destination_dir(self):
        while True:
            console.print("请输入目标目录绝对路径(禁止直接使用磁盘根目录)：",style="cyan")
            destination=Path(input())
            is_overlap=False
            if self.source_dir.resolve() == destination.resolve() or self.source_dir.resolve().is_relative_to(destination.resolve()) or destination.resolve().is_relative_to(self.source_dir.resolve()):
                is_overlap=True
            if not destination.is_absolute():
                continue
            if str(destination)==str(destination.parent):
                console.print("禁止直接使用磁盘根目录！请重新输入！",style="bold red")
                continue
            if destination.exists() and destination.is_dir():
                if is_overlap:
                    console.print("目标目录与源目录存在重合关系，请重新输入！",style="bold red")
                    continue
                self.destination_dir=destination
                console.print("目标路径设置成功！",style="bold green")
                console.print("\n按回车键继续……",style="cyan")
                input()
                console.clear()
                break
            elif destination.exists() and not destination.is_dir():
                console.print("目标不是目录，请重新输入！",style="bold red")
                continue
            else:
                if not Path(destination.anchor).exists():
                    console.print("目标路径不可达，请重新输入！",style="bold red")
                    continue
                else:
                    if is_overlap:
                        console.print("目标目录与源目录存在重合关系，请重新输入！",style="bold red")
                        continue
                    self.destination_dir=destination
                    console.print("目标路径设置成功！",style="bold green")
                    console.print("\n按回车键继续……",style="cyan")
                    input()
                    console.clear()
                    break        
    def create_organizer(self):
        self.organizer=Organizer(source_dir=self.source_dir,destination_dir=self.destination_dir,source_files=self.source_files)
    def print_main_menu2(self):
        file_num=len(self.source_files)
        sum_size=0
        for file in self.source_files:
            sum_size+=file.size_bytes
        console.print(f"[cyan]2/4[/]\n[yellow]扫描文件……[/]\n\n[bold green]共发现[/][cyan] {file_num} [/][bold green]个文件\n占用空间[/][cyan] {sum_size} [/][bold green]字节[/]")
        console.print("\n按回车键继续……",style="cyan")
        input()
        console.clear()
        console.print("[cyan]3/4[/]\n")
        self.organizer.set_files_can_move()
        self.organizer.set_files_cannot_move()
        files_can_move=self.organizer.files_can_move
        files_cannot_move=self.organizer.files_cannot_move
        self.organizer.print_view_actions(files_can_move=files_can_move,files_cannot_move=files_cannot_move)
        panel = Panel(
            f"[bold green]预计移动[/][cyan]{len(files_can_move)}[/][bold green]个文件，[/][bold red]跳过[/][cyan]{len(files_cannot_move)}[/][bold red]个冲突文件[/]\n[yellow]所有同名文件均会保留，不会覆盖已有文件。[/]",
            title="Preview",
            border_style="cyan",
            padding=(1, 4)
        )
        console.print(panel)
        console.print("\n按回车键继续……",style="cyan")
        input()
        console.clear()
    def copy_files(self):
        confirm: bool=False
        while True:
            console.print("[cyan]确认执行整理？(默认不执行) ([/][bold green]y[/][cyan]/[/][bold red]N[/][cyan]):[/]")
            choice=input().strip().lower()
            if choice=="y":
                self.organizer.create_destination_dirs()
                confirm=True
                break
            elif choice=="n" or (not choice):
                break
            else:
                console.print("输入有误，请重新输入！",style="bold red")
        if confirm==False:
            console.print("用户已取消执行！",style="bold red")
            logger.info("用户取消整理操作")
            console.print("\n按回车键退出……",style="cyan")
            input()
            console.clear()
            return
        else:
            console.print("[cyan]4/4[/]\n[yellow]正在整理文件……[/]")
            self.organizer.copy_files()
            console.print("[bold green]整理完成！[/]\n\n[cyan]整理结果:[/]")
            panel = Panel(
                f"[cyan]已扫描文件：{len(self.organizer.source_files)}[/]\n[bold green]移动成功：{len(self.organizer.files_moved)}[/]\n[bold red]移动失败：{len(self.organizer.files_fail_moved)}[/]\n[yellow]存在同名文件跳过移动：{len(self.organizer.files_cannot_move)}[/]",
                title="Result",
                border_style="cyan",
                padding=(1, 4)
            )
            console.print(panel)
            console.print("\n按回车键退出……",style="cyan")
            input()
            console.clear()
            return
        