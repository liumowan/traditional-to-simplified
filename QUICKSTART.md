# 快速开始指南

## 5 分钟快速上手

### 步骤 1：获取项目

```bash
git clone https://github.com/yourusername/traditional-to-simplified.git
cd traditional-to-simplified
```

或者直接下载 ZIP 文件并解压。

### 步骤 2：安装依赖（可选）

脚本会自动安装依赖，但您也可以手动安装：

```bash
pip install -r requirements.txt
```

### 步骤 3：运行转换

**方法一：直接运行 Python 脚本**

```bash
python convert.py
```

**方法二：使用运行脚本**

- Windows: 双击 `run.bat`
- Linux/Mac: 运行 `bash run.sh`

### 步骤 4：查看结果

脚本会显示转换进度和统计信息：

```
使用 opencc 库进行转换
正在转换目录名...
找到 100 个 Markdown 文件
开始转换文件内容和文件名...
进度: 100/100

转换完成！
已转换内容: 50 个文件
已重命名: 5 个文件
跳过（无需转换）: 45 个文件
已转换目录: 2 个
```

## 常见问题

### Q: 如何只转换特定目录？

A: 将 `convert.py` 复制到目标目录，然后运行脚本。

### Q: 转换会修改原文件吗？

A: 是的，会直接修改原文件。建议先备份重要文件。

### Q: 支持哪些文件格式？

A: 目前只支持 `.md` (Markdown) 文件。

### Q: 如何添加自定义繁体字映射？

A: 编辑 `convert.py` 中的 `MANUAL_MAP` 字典。

## 需要帮助？

- 查看 [README.md](README.md) 获取详细文档
- 提交 [Issue](https://github.com/yourusername/traditional-to-simplified/issues) 报告问题
- 查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何贡献代码

