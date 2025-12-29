# 项目结构

```
traditional-to-simplified/
├── convert.py              # 主转换脚本
├── requirements.txt        # Python 依赖包
├── README.md              # 项目说明文档
├── LICENSE                # MIT 许可证
├── CHANGELOG.md           # 更新日志
├── .gitignore            # Git 忽略文件配置
├── run.bat               # Windows 运行脚本
├── run.sh                # Linux/Mac 运行脚本
└── example.md            # 示例文件（繁体中文）
```

## 文件说明

- **convert.py**: 核心转换脚本，包含所有转换逻辑
- **requirements.txt**: 项目依赖的 Python 包
- **README.md**: 详细的使用说明和项目介绍
- **LICENSE**: MIT 开源许可证
- **CHANGELOG.md**: 版本更新记录
- **.gitignore**: Git 版本控制忽略文件配置
- **run.bat**: Windows 系统快速运行脚本
- **run.sh**: Linux/Mac 系统快速运行脚本
- **example.md**: 繁体中文示例文件，可用于测试

## 使用流程

1. 将整个项目文件夹复制到包含 Markdown 文件的目录
2. 运行 `python convert.py` 或使用对应的运行脚本
3. 脚本会自动转换当前目录及子目录下的所有 `.md` 文件

