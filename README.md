# Smart File Organizer

**智能文件整理工具 | v1.0.0**

一款基于 Python 开发的轻量级文件自动分类整理工具，采用 Rich 构建终端交互界面，帮助用户快速整理杂乱的文件目录。

无需复杂配置，只需指定源目录和目标目录，即可完成文件的自动分类与复制整理。

## 功能特性

- **自动分类**：根据文件扩展名识别文件类型。

- **整理预览**：执行前展示文件名称、分类及整理状态。

- **冲突检测**：检测目标目录中的同名文件并跳过。

- **路径验证**：检查目录有效性，避免源目录与目标目录重合。

- **操作确认**：用户确认后才执行文件整理。

- **原文件保留**：采用复制方式整理，不主动删除源文件。

- **结果统计**：展示成功、失败及冲突文件数量。

- **终端交互**：基于 Rich 实现彩色文本、表格及分步骤操作界面。

## 下载与使用

### Windows 用户

前往 [GitHub Releases](https://github.com/2084751723-star/smart_file_organizer/releases) 页面下载最新版本的 `SmartFileOrganizer.exe`。

无需安装 Python 或其他依赖，双击即可运行。

### 使用流程

1. 启动 Smart File Organizer。

2. 输入需要整理的源目录绝对路径。

3. 输入用于存放整理结果的目标目录绝对路径。

4. 查看文件分类及整理方案。

5. 输入 `y` 确认执行，或输入 `n` 取消操作。

6. 等待整理完成，查看结果统计。

## 文件分类

| 分类      | 文件类型             |
| --------- | -------------------- |
| Images    | 图片文件             |
| Documents | 文档文件             |
| Videos    | 视频文件             |
| Audio     | 音频文件             |
| Archives  | 压缩文件             |
| Code      | 编程及源代码文件     |
| Data      | 数据文件             |
| Others    | 其他未识别类型的文件 |

## 开发者指南

### 环境要求

- Python 3.13 或更高版本

- Git

- Rich 13.0 或更高版本

### 克隆项目

```
git clone https://github.com/2084751723-star/smart_file_organizer.gitcd smart_file_organizer
```

### 创建虚拟环境

```
python -m venv .venv.venv\Scripts\Activate.ps1
```

### 安装项目及依赖

```
python -m pip install -e .
```

### 启动程序

```
smart-file-organizer
```

也可以通过 Python 模块方式启动：

```
python -m file_organizer.main
```

### 构建 Windows 可执行文件

```
python -m pip install pyinstallerpyinstaller SmartFileOrganizer.spec
```

构建完成后，可执行文件位于：

```
dist/SmartFileOrganizer.exe
```

## 项目结构

```
smart_file_organizer/├── src/│   └── file_organizer/│       ├── __init__.py│       ├── main.py│       ├── cli.py│       ├── organizer.py│       ├── scanner.py│       ├── classifier.py│       ├── models.py│       └── logger.py├── tests/├── .gitignore├── .gitattributes├── pyproject.toml├── requirements.txt├── SmartFileOrganizer.spec└── README.md
```

## 技术栈

| 技术        | 用途           |
| ----------- | -------------- |
| Python      | 核心程序开发   |
| pathlib     | 文件路径管理   |
| shutil      | 文件复制操作   |
| dataclasses | 文件信息建模   |
| logging     | 程序运行日志   |
| Rich        | 终端界面渲染   |
| PyInstaller | 可执行文件构建 |
| Git         | 版本控制       |

## 注意事项

- 当前版本仅整理源目录下的直接文件，不递归处理子目录。

- 当前版本采用复制而非移动的方式整理文件。

- 整理过程中请勿移动、删除或修改相关文件。

- 建议首次使用时选择非重要文件进行测试。

- 独立 EXE 版本暂不保证运行日志能够持久保存。

## 问题反馈

如果在使用过程中遇到问题，或有任何功能建议，欢迎通过 [GitHub Issues](https://github.com/2084751723-star/smart_file_organizer/issues) 进行反馈。

如果这个项目对你有所帮助，欢迎点亮 Star ⭐。
