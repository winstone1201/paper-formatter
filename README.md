# 论文排版Agent（Word版）

一键将论文转换为符合中文学术论文格式规范的Word文档。

## 功能特性

- ✅ 支持中文学术论文标准格式规范
- ✅ 自动解析论文内容（标题、作者、摘要、关键词、正文、参考文献）
- ✅ 支持多种期刊格式（默认格式、计算机学报、软件学报等）
- ✅ 直接生成Word文档（.docx格式），无需安装LaTeX
- ✅ 提供命令行和Web两种使用方式

## 格式规范

系统严格按照以下规范生成Word文档：

### 页面设置
- 上边距：2.5cm
- 下边距：2.5cm
- 左边距：3.0cm
- 右边距：2.0cm

### 行间距
- 1.5倍行距

### 字体设置
- **一级标题**：三号黑体，居中，上下间距0.5行
- **二级标题**：小四号黑体，左对齐
- **三级标题**：五号黑体，左对齐
- **正文**：五号宋体，首行缩进2字符（英文字体使用Times New Roman）

### 参考文献
- 遵循GB/T 7714-2015顺序编码制
- 方括号数字编号格式

## 安装

### 系统要求
- Python 3.7+
- 无需安装LaTeX或TeX环境

### Python依赖
```bash
pip install -r requirements.txt
```

## 使用方法

### 1. 命令行方式

#### 格式化文件
```bash
python cli.py sample_paper.txt -o output.docx
```

#### 选择期刊格式
```bash
python cli.py sample_paper.txt -j 计算机学报 -o output.docx
```

#### 直接输入文本
```bash
python cli.py "论文标题
作者：张三
摘要：..." -t -o output.docx
```

#### 查看帮助
```bash
python cli.py --help
```

### 2. Web界面方式

启动Web服务器：
```bash
python web.py
```

然后在浏览器中访问：http://localhost:5000

Web界面功能：
- 输入论文内容
- 选择期刊格式
- 一键生成并下载Word文档

### 3. 编程方式

```python
from paper_formatter.agent import PaperFormatterAgent

agent = PaperFormatterAgent(journal_name="default")

# 格式化文本并保存
agent.format_text(paper_text, "output.docx")

# 格式化文件
agent.format_file("input.txt", "output.docx")
```

## 输入格式

论文内容应按以下格式组织：

```
论文标题
作者：作者1，作者2
单位：作者单位
摘要：论文摘要内容
关键词：关键词1；关键词2；关键词3

一、引言
引言内容段落1
引言内容段落2

二、相关工作
相关工作内容

[1] 参考文献1
[2] 参考文献2
```

## 示例

运行示例代码：
```bash
python example.py
```

这将生成：
- `example_output.docx` - 默认格式示例

## 项目结构

```
论文排版/
├── paper_formatter/       # 核心模块
│   ├── __init__.py
│   ├── agent.py          # Agent主模块
│   ├── format_config.py  # 格式配置
│   ├── parser.py         # 论文解析器
│   └── formatter.py      # Word格式化引擎
├── cli.py                # 命令行界面
├── web.py                # Web界面
├── example.py            # 使用示例
├── sample_paper.txt      # 示例论文
├── requirements.txt      # 依赖包
└── README.md            # 说明文档
```

## 技术栈

- Python 3.7+
- python-docx：Word文档生成
- Flask：Web框架
- Flask-CORS：跨域支持

## 注意事项

1. 输入文件建议使用UTF-8编码
2. 参考文献格式应符合GB/T 7714-2015标准
3. 章节标题使用"一、"、"二、"或"1、"、"2、"等格式
4. 输出文件为.docx格式，需要Microsoft Word或兼容软件打开
5. 无需安装LaTeX环境，直接生成Word文档

## 常见问题

### Q: 生成的Word文档格式不正确
A: 请确保已正确安装python-docx库：
```bash
pip install python-docx
```

### Q: 中文显示乱码
A: 请确保输入文件使用UTF-8编码保存。

### Q: 字体显示不正确
A: 请确保系统中已安装宋体和黑体字体（Windows系统通常已自带）。

## 许可证

MIT License
