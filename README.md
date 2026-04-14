# 文本数据清洗工具包

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![uv](https://img.shields.io/badge/uv-package%20manager-dea584?logo=uv)](https://github.com/astral-sh/uv)

一个用于文本数据清洗的 Python 工具包，提供标准化的日志记录和数据处理流程。

## ✨ 功能特性

- **文本清洗**：去除特殊字符、规范化空白、处理空值
- **日志记录**：统一的日志格式，自动记录清洗过程和数据统计
- **模块化设计**：清晰的包结构，便于扩展新的清洗规则

## 📁 项目结构
```bash
.
├── src/tools/ # 核心工具包
│ ├── logger/ # 日志模块
│ │ └── logger.py # 日志配置与初始化
│ ├── text/ # 文本处理模块
│ │ └── cleaner.py # 文本清洗主逻辑
│ └── file/ # 文件处理模块（预留）
├── scripts/ # 运行脚本
│ └── run_test.py # 测试执行入口
├── tests/ # 单元测试
│ └── test_cleaner.py # 清洗功能测试
├── docs/ # 详细文档
├── logs/ # 日志输出目录
├── pyproject.toml # 项目配置与依赖
└── README.md # 项目说明
```

# 🚀 快速开始

## 环境要求

- Python 3.10 或更高版本
- [uv](https://github.com/astral-sh/uv)（推荐的包管理器）

## 安装步骤

```bash
# 1. 克隆项目（或进入项目目录）
cd your-project-name

# 2. 创建虚拟环境
uv venv

# 3. 安装依赖（可编辑模式）
uv pip install -e .

# 4. 激活虚拟环境
source .venv/bin/activate  # Linux / macOS
# 或
.venv\Scripts\activate     # Windows
```

# 基本用法

## 导入清洗模块
from src.tools.text.cleaner import clean_text

## 清洗单条文本
```bash
 dirty_text = "Hello   World!\n\n这是  一段 乱码\t文本。"
 cleaned = clean_text(dirty_text)
 print(cleaned)
```
### 输出: "Hello World! "

# 🧪 运行测试
## 使用脚本入口运行
python scripts/run_test.py

## 或直接使用 pytest
pytest tests/ -v

# 📦 主要依赖
- 依赖	    版本	     用途
- Python	3.10+	运行环境
- pytest	7.0+	单元测试框架
💡 后续计划添加：pandas（数据处理）、matplotlib（可视化）、seaborn（统计绘图）

# 🔧 开发计划
- 添加批量文件处理功能（file 模块）
- 集成 pandas 支持 DataFrame 列清洗
- 添加数据可视化模块（季度/品类销量图）
- 完善单元测试覆盖率

# 📝 更新日志
[0.1.0] - 2026-04-13
- 初始化项目结构
- 实现基础日志模块
- 实现文本清洗核心功能
- 搭建测试框架

[不算更新] -2026-04-14
- 测试拉下来，改一点，再传回去
- 修改内容在这里，检查
# 👤 作者
[mjolnir_or2]