# 贡献指南

感谢您对项目的关注！我们欢迎所有形式的贡献。

## 如何贡献

### 报告问题

如果您发现了 bug 或有功能建议，请：

1. 检查 [Issues](https://github.com/yourusername/traditional-to-simplified/issues) 中是否已有相关问题
2. 如果没有，请创建新的 Issue，详细描述问题或建议

### 提交代码

1. Fork 本仓库
2. 创建您的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

### 代码规范

- 遵循 PEP 8 Python 代码规范
- 添加适当的注释和文档字符串
- 确保代码通过基本的语法检查

### 添加新的繁体字映射

如果您发现某些繁体字没有被正确转换，可以在 `convert.py` 中的 `MANUAL_MAP` 字典中添加映射：

```python
MANUAL_MAP = {
    '繁體字': '简体字',
    # 添加您的映射...
}
```

## 开发环境设置

1. 克隆仓库
```bash
git clone https://github.com/yourusername/traditional-to-simplified.git
cd traditional-to-simplified
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 运行测试
```bash
python convert.py
```

## 许可证

通过贡献代码，您同意您的贡献将在 MIT 许可证下发布。

