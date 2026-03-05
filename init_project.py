#!/usr/bin/env python3
"""
项目初始化脚本
用于创建标准的 Python 项目结构

注意: 此脚本用于初始化 Python 项目结构，创建标准目录和基础文件
"""

import os
import sys


def create_directory(path):
    """创建目录（如果不存在）"""
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"✅ 创建目录: {path}")
    else:
        print(f"⚠️ 目录已存在: {path}")


def create_file(path, content=""):
    """创建文件（如果不存在）"""
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ 创建文件: {path}")
    else:
        print(f"⚠️ 文件已存在: {path}")


def init_project():
    """初始化项目结构"""
    print("🚀 开始初始化项目...")
    
    # 创建目录结构
    create_directory("src")
    create_directory("tests")
    create_directory("docs")
    
    # 创建 README.md
    readme_content = """# Test Claw

这是一个测试项目，用于验证 OpenClaw 与 GitHub 的集成工作流。

## 项目结构

```
.
├── src/          # 源代码目录
├── tests/        # 测试文件目录
├── docs/         # 文档目录
└── init_project.py  # 项目初始化脚本
```

## 快速开始

```bash
python init_project.py
```

## 开发

- 使用 `src/` 存放主要代码
- 使用 `tests/` 存放测试文件
- 使用 `docs/` 存放项目文档
"""
    create_file("README.md", readme_content)
    
    # 创建 src/main.py
    main_content = """#!/usr/bin/env python3
\"\"\"主程序入口\"\"\"\n\n\ndef main():\n    \"\"\"主函数\"\"\"\n    print(\"Hello from test-claw!\")\n\n\nif __name__ == \"__main__\":\n    main()\n"""
    create_file("src/main.py", main_content)
    
    # 创建 tests/test_main.py
    test_content = """#!/usr/bin/env python3
\"\"\"测试文件\"\"\"\n\nimport unittest\n\n\nclass TestMain(unittest.TestCase):\n    \"\"\"测试主模块\"\"\"\n    \n    def test_example(self):\n        \"\"\"示例测试\"\"\"\n        self.assertTrue(True)\n\n\nif __name__ == \"__main__\":\n    unittest.main()\n"""
    create_file("tests/test_main.py", test_content)
    
    print("\n✨ 项目初始化完成！")
    print("项目结构:")
    for root, dirs, files in os.walk('.'):
        level = root.replace('.', '').count(os.sep)
        indent = ' ' * 2 * level
        print(f'{indent}{os.path.basename(root)}/')
        sub_indent = ' ' * 2 * (level + 1)
        for file in files:
            print(f'{sub_indent}{file}')


if __name__ == "__main__":
    init_project()

# Issue: 由 OpenClaw 自动创建并关联
