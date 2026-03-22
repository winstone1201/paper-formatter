"""
中文学术论文格式规范配置模块
定义中文学术论文的标准格式要求（LaTeX/CTeX标准）
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class LaTeXFontConfig:
    """LaTeX字体配置"""
    main_font: str = "宋体"  # 正文主字体
    english_font: str = "Times New Roman"  # 英文字体
    
    # 字号（LaTeX标准字号）
    title_size: str = "erhao"  # 二号
    author_size: str = "xiaosi"  # 小四号
    affiliation_size: str = "xiaowu"  # 小五号
    abstract_keyword_title_size: str = "xiaosi"  # 小四号
    abstract_keyword_content_size: str = "xiaosi"  # 小四号
    section_size: str = "sihao"  # 四号
    subsection_size: str = "xiaosi"  # 小四号
    subsubsection_size: str = "xiaosi"  # 小四号
    body_size: str = "xiaosi"  # 小四号


@dataclass
class LaTeXPageConfig:
    """LaTeX页面配置"""
    paper_size: str = "a4paper"
    top_margin: float = 3.5  # 上边距 3.5cm
    bottom_margin: float = 2.5  # 下边距 2.5cm
    left_margin: float = 2.5  # 左边距 2.5cm
    right_margin: float = 2.5  # 右边距 2.5cm
    line_spacing: str = "onehalfspacing"  # 1.5倍行距


@dataclass
class LaTeXTitleConfig:
    """LaTeX标题配置"""
    # 一级标题：三号黑体，居中，上下间距0.5行
    title_font: str = "heiti"
    title_size: str = "sanhao"
    title_align: str = "centering"
    title_spacing: str = "0.5"
    
    # 二级标题：小四号黑体，左对齐
    section_font: str = "heiti"
    section_size: str = "xiaosi"
    section_align: str = "flushleft"
    
    # 三级标题：五号黑体，左对齐
    subsection_font: str = "heiti"
    subsection_size: str = "wuhao"
    subsection_align: str = "flushleft"


@dataclass
class LaTeXReferenceConfig:
    """LaTeX参考文献配置"""
    format: str = "GB/T 7714-2015"
    style: str = "numerical"  # 顺序编码制
    bibtex_style: str = "gbt7714-numerical"


@dataclass
class LaTeXTableConfig:
    """LaTeX表格配置"""
    use_booktabs: bool = True  # 使用三线表
    caption_position: str = "above"  # 表题在表上方


@dataclass
class LaTeXFigureConfig:
    """LaTeX图片配置"""
    use_centering: bool = True  # 图片居中
    caption_position: str = "below"  # 图题在图下方


@dataclass
class ChineseAcademicPaperFormat:
    """中文学术论文格式规范（LaTeX/CTeX）"""
    font: LaTeXFontConfig = None
    page: LaTeXPageConfig = None
    title: LaTeXTitleConfig = None
    reference: LaTeXReferenceConfig = None
    table: LaTeXTableConfig = None
    figure: LaTeXFigureConfig = None

    def __post_init__(self):
        if self.font is None:
            self.font = LaTeXFontConfig()
        if self.page is None:
            self.page = LaTeXPageConfig()
        if self.title is None:
            self.title = LaTeXTitleConfig()
        if self.reference is None:
            self.reference = LaTeXReferenceConfig()
        if self.table is None:
            self.table = LaTeXTableConfig()
        if self.figure is None:
            self.figure = LaTeXFigureConfig()


# 预定义的格式规范
DEFAULT_FORMAT = ChineseAcademicPaperFormat()

# 常见期刊格式规范示例
JOURNAL_FORMATS = {
    "default": DEFAULT_FORMAT,
    "计算机学报": ChineseAcademicPaperFormat(
        font=LaTeXFontConfig(body_size="xiaowu"),  # 小五号
        page=LaTeXPageConfig(
            top_margin=2.2,
            bottom_margin=2.2,
            left_margin=2.5,
            right_margin=2.5
        )
    ),
    "软件学报": ChineseAcademicPaperFormat(
        font=LaTeXFontConfig(body_size="xiaowu"),
        page=LaTeXPageConfig(
            top_margin=2.54,
            bottom_margin=2.54,
            left_margin=3.17,
            right_margin=3.17
        )
    ),
}


def get_format(journal_name: str = "default") -> ChineseAcademicPaperFormat:
    """
    获取指定期刊的格式规范
    
    Args:
        journal_name: 期刊名称，默认为"default"
    
    Returns:
        对应的格式规范对象
    """
    return JOURNAL_FORMATS.get(journal_name, DEFAULT_FORMAT)
