# 运行环境

基础转换只需要 Python 3.9 及以上，使用标准库读取 .xlsx。脚本优先使用已安装的 MarkItDown，缺少依赖或转换失败时自动尝试基础转换。无需联网安装即可使用基础转换。

如需使用 MarkItDown，可在获得环境安装授权后在虚拟环境中运行以下命令。

```sh
python3 -m pip install -r scripts/requirements.txt
python3 -c "from markitdown import MarkItDown; print('markitdown OK')"
```

命令中的 scripts/requirements.txt 相对于 Skill 目录。安装和运行应使用同一个 Python 环境。无需为基础转换安装 pip 或修改系统环境。

## 限制

- 基础转换保留单元格值和行号，日期可能显示为序列号。公式优先使用缓存值，缺少缓存时显示公式。
- 不重新计算公式，不完整还原样式、合并单元格或图表。嵌入图片按工作表提取。
- 文件损坏、加密或超过基础转换的大小限制时，报告具体原因，使用可用的表格工具或请用户提供可读版本。
