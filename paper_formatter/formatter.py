"""
Word论文格式化引擎
将解析后的论文内容转换为符合中文学术论文格式规范的Word文档
"""

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from typing import Optional, List

from .format_config import ChineseAcademicPaperFormat, get_format
from .parser import PaperContent


class WordFormatter:
    """Word格式化器"""

    def __init__(self, format_config: Optional[ChineseAcademicPaperFormat] = None):
        """
        初始化格式化器
        
        Args:
            format_config: 格式配置对象，如果为None则使用默认配置
        """
        self.format_config = format_config or get_format()
        self.doc = Document()

    def format(self, content: PaperContent) -> Document:
        """
        格式化论文内容
        
        Args:
            content: 论文内容对象
        
        Returns:
            格式化后的Word文档对象
        """
        self.doc = Document()
        
        # 设置页面格式
        self._setup_page()
        
        # 添加论文标题
        self._add_title(content.title)
        
        # 添加作者信息
        self._add_authors(content.authors, content.affiliation)
        
        # 添加摘要和关键词
        if content.abstract:
            self._add_abstract(content.abstract)
        if content.keywords:
            self._add_keywords(content.keywords)
        
        # 添加章节内容
        self._add_sections(content.sections)
        
        # 添加参考文献
        if content.references:
            self._add_references(content.references)
        
        return self.doc

    def _setup_page(self):
        """设置页面格式"""
        section = self.doc.sections[0]
        page = self.format_config.page
        
        # 设置页边距
        section.top_margin = Cm(page.top_margin)
        section.bottom_margin = Cm(page.bottom_margin)
        section.left_margin = Cm(page.left_margin)
        section.right_margin = Cm(page.right_margin)

    def _set_font(self, run, font_name: str, font_size: str, bold: bool = False):
        """
        设置字体格式
        
        Args:
            run: docx run对象
            font_name: 字体名称
            font_size: 字号（中文编号，如"sanhao", "xiaosi", "wuhao"）
            bold: 是否加粗
        """
        # 字号映射表（磅值）
        size_map = {
            'chuhao': 42,    # 初号
            'xiaochu': 36,   # 小初
            'yihao': 26,     # 一号
            'xiaoyi': 24,    # 小一
            'erhao': 22,     # 二号
            'xiaoer': 18,    # 小二
            'sanhao': 16,    # 三号
            'xiaosan': 15,   # 小三
            'sihao': 14,     # 四号
            'xiaosi': 12,    # 小四
            'wuhao': 10.5,   # 五号
            'xiaowu': 9,     # 小五
            'liuhao': 7.5,   # 六号
            'xiaoliu': 6.5,  # 小六
            'qihao': 5.5,    # 七号
            'bahao': 5,      # 八号
        }
        
        # 设置字体
        run.font.name = 'Times New Roman'  # 英文字体
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)  # 中文字体
        
        # 设置字号
        if font_size in size_map:
            run.font.size = Pt(size_map[font_size])
        
        # 设置加粗
        run.font.bold = bold

    def _add_title(self, title: str):
        """添加论文标题"""
        if not title:
            return
        
        # 添加空行
        self.doc.add_paragraph()
        
        # 添加标题
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        run = paragraph.add_run(title)
        self._set_font(run, '黑体', 'erhao', bold=True)

    def _add_authors(self, authors: list, affiliation: str):
        """添加作者信息"""
        if not authors:
            return
        
        # 添加空行
        self.doc.add_paragraph()
        
        # 作者姓名
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        author_text = '，'.join(authors)
        run = paragraph.add_run(author_text)
        self._set_font(run, '楷体', 'xiaosi')
        
        # 单位信息
        if affiliation:
            paragraph = self.doc.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = paragraph.add_run(affiliation)
            self._set_font(run, '宋体', 'xiaowu')

    def _add_abstract(self, abstract: str):
        """添加摘要"""
        # 添加空行
        self.doc.add_paragraph()
        
        # 摘要标题
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = paragraph.add_run("摘要")
        self._set_font(run, '黑体', 'xiaosi', bold=True)
        
        # 摘要内容
        paragraph = self.doc.add_paragraph()
        run = paragraph.add_run(abstract)
        self._set_font(run, '宋体', 'xiaosi')
        
        # 设置首行缩进和行距
        paragraph.paragraph_format.first_line_indent = Cm(0.74)  # 2字符
        paragraph.paragraph_format.line_spacing = 1.5

    def _add_keywords(self, keywords: list):
        """添加关键词"""
        if not keywords:
            return
        
        keywords_text = '；'.join(keywords)
        
        paragraph = self.doc.add_paragraph()
        
        # "关键词："标签
        run = paragraph.add_run("关键词")
        self._set_font(run, '黑体', 'xiaosi', bold=True)
        run = paragraph.add_run("：")
        self._set_font(run, '黑体', 'xiaosi', bold=True)
        
        # 关键词内容
        run = paragraph.add_run(keywords_text)
        self._set_font(run, '宋体', 'xiaosi')

    def _add_sections(self, sections: list):
        """添加章节内容"""
        if not sections:
            return
        
        for section in sections:
            self._add_section(section)

    def _add_section(self, section: dict):
        """添加单个章节"""
        title = section['title']
        content = section['content']
        level = section.get('level', 1)
        
        # 添加章节标题
        self._add_section_title(title, level)
        
        # 添加章节内容
        if content:
            self._add_section_content(content)

    def _add_section_title(self, title: str, level: int):
        """添加章节标题"""
        # 添加空行
        self.doc.add_paragraph()
        
        paragraph = self.doc.add_paragraph()
        
        # 根据级别设置格式
        if level == 1:
            # 一级标题：四号黑体，加粗，左对齐
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(title)
            self._set_font(run, '黑体', 'sihao', bold=True)
            paragraph.paragraph_format.space_before = Pt(6)
            paragraph.paragraph_format.space_after = Pt(6)
        elif level == 2:
            # 二级标题：小四号黑体，加粗，左对齐
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(title)
            self._set_font(run, '黑体', 'xiaosi', bold=True)
        elif level == 3:
            # 三级标题：小四号宋体，加粗，左对齐
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(title)
            self._set_font(run, '宋体', 'xiaosi', bold=True)
        elif level == 4:
            # 四级标题：小四号宋体，常规，左对齐
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(title)
            self._set_font(run, '宋体', 'xiaosi', bold=False)
        else:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(title)
            self._set_font(run, '宋体', 'xiaosi', bold=False)

    def _add_section_content(self, content: str):
        """添加章节内容"""
        paragraphs = content.split('\n')
        
        for para_text in paragraphs:
            if not para_text.strip():
                continue
            
            paragraph = self.doc.add_paragraph()
            run = paragraph.add_run(para_text.strip())
            self._set_font(run, '宋体', 'xiaosi')
            
            # 设置首行缩进和行距
            paragraph.paragraph_format.first_line_indent = Cm(0.74)  # 2字符
            paragraph.paragraph_format.line_spacing = 1.5

    def _add_references(self, references: list):
        """添加参考文献"""
        # 添加空行
        self.doc.add_paragraph()
        
        # 参考文献标题
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run("参考文献")
        self._set_font(run, '黑体', 'sihao', bold=True)
        
        # 添加参考文献条目
        for i, ref in enumerate(references, 1):
            paragraph = self.doc.add_paragraph()
            run = paragraph.add_run(f"[{i}] {ref}")
            self._set_font(run, '宋体', 'xiaowu')
            
            # 设置悬挂缩进
            paragraph.paragraph_format.first_line_indent = Cm(-0.74)
            paragraph.paragraph_format.left_indent = Cm(0.74)

    def save(self, output_path: str, content: PaperContent):
        """
        保存Word文件
        
        Args:
            output_path: 输出文件路径
            content: 论文内容对象
        """
        doc = self.format(content)
        doc.save(output_path)


# 为了保持向后兼容，保留PaperFormatter别名
PaperFormatter = WordFormatter
