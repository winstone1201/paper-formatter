"""
论文解析模块
解析输入的论文内容，提取标题、作者、摘要、关键词、正文、参考文献等
"""

import re
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class PaperContent:
    """论文内容数据结构"""
    title: str = ""
    authors: List[str] = None
    affiliation: str = ""
    abstract: str = ""
    keywords: List[str] = None
    sections: List[dict] = None
    references: List[str] = None
    original_text: str = ""

    def __post_init__(self):
        if self.authors is None:
            self.authors = []
        if self.keywords is None:
            self.keywords = []
        if self.sections is None:
            self.sections = []
        if self.references is None:
            self.references = []


class PaperParser:
    """论文解析器"""

    def __init__(self):
        self.patterns = {
            'title': r'^(.{1,50})$',
            'author': r'作者[：:]\s*(.+)',
            'affiliation': r'单位[：:]\s*(.+)',
            'abstract': r'摘要[：:]\s*(.+?)(?=\n关键词|$)',
            'keywords': r'关键词[：:]\s*(.+)',
            'section': r'^([一二三四五六七八九十]+[、.]\s*.+)$|^（[一二三四五六七八九十]+）\s*.+$|^（\d+）\s*.+$|^第[一二三四五六七八九十]+条\s*.+$|^([0-9]+(?:\.[0-9]+)*)[、.]?\s*.+$',
            'reference': r'^\[(\d+)\]\s*(.+)'
        }
        self.section_levels = []  # 记录已解析的章节级别

    def parse(self, text: str) -> PaperContent:
        """
        解析论文文本
        
        Args:
            text: 论文原始文本
        
        Returns:
            解析后的论文内容对象
        """
        content = PaperContent(original_text=text)
        lines = text.split('\n')
        
        current_section = None
        current_paragraph = []
        in_references = False
        self.section_levels = []  # 重置章节级别记录

        for i, line in enumerate(lines):
            line = line.strip()
            if not line:
                continue

            # 解析标题（第一行）
            if i == 0 and not content.title:
                content.title = line
                continue

            # 解析作者
            author_match = re.search(self.patterns['author'], line)
            if author_match and not content.authors:
                authors_text = author_match.group(1)
                content.authors = [a.strip() for a in authors_text.split(',，')]
                continue

            # 解析单位
            affil_match = re.search(self.patterns['affiliation'], line)
            if affil_match and not content.affiliation:
                content.affiliation = affil_match.group(1).strip()
                continue

            # 解析摘要
            abstract_match = re.search(self.patterns['abstract'], line, re.DOTALL)
            if abstract_match and not content.abstract:
                content.abstract = abstract_match.group(1).strip()
                continue

            # 解析关键词
            keywords_match = re.search(self.patterns['keywords'], line)
            if keywords_match and not content.keywords:
                keywords_text = keywords_match.group(1)
                content.keywords = [k.strip() for k in keywords_text.split(',，;；')]
                continue

            # 解析参考文献
            ref_match = re.match(self.patterns['reference'], line)
            if ref_match:
                in_references = True
                ref_num = int(ref_match.group(1))
                ref_text = ref_match.group(2).strip()
                if ref_num <= len(content.references):
                    content.references[ref_num - 1] = ref_text
                else:
                    while len(content.references) < ref_num - 1:
                        content.references.append("")
                    content.references.append(ref_text)
                continue

            # 解析章节
            section_match = re.match(self.patterns['section'], line)
            if section_match and not in_references:
                if current_section and current_paragraph:
                    current_section['content'] = '\n'.join(current_paragraph)
                    content.sections.append(current_section)
                
                level = self._get_section_level(line)
                self.section_levels.append(level)  # 记录章节级别
                
                current_section = {
                    'title': line,
                    'level': level,
                    'content': ''
                }
                current_paragraph = []
                continue

            # 收集段落内容
            if current_section is not None:
                current_paragraph.append(line)

        # 添加最后一个章节
        if current_section and current_paragraph:
            current_section['content'] = '\n'.join(current_paragraph)
            content.sections.append(current_section)

        return content

    def _get_section_level(self, title: str) -> int:
        """
        获取章节级别
        
        Args:
            title: 章节标题
        
        Returns:
            章节级别（1-4）
        """
        # 1. 中文数字编号（如：一、引言，二、方法）
        if re.match(r'^[一二三四五六七八九十]+[、.]', title):
            return 1
        
        # 2. 中文数字带括号（如：（一）引言，（二）方法）
        if re.match(r'^（[一二三四五六七八九十]+）', title):
            return 2
        
        # 3. 阿拉伯数字带括号（如：（1）引言，（2）方法）
        if re.match(r'^（\d+）', title):
            return 3
        
        # 4. 中文序数词（如：第一条，第二条）
        if re.match(r'^第[一二三四五六七八九十]+条', title):
            return 1
        
        # 5. 阿拉伯数字编号（如：1. 引言，2. 方法，1.1 子节，1.1.1 子子节）
        num_match = re.match(r'^([0-9]+(?:\.[0-9]+)*)[、.]?\s*', title)
        if num_match:
            num_part = num_match.group(1)
            # 按点号分割，级别等于分割后的数字个数
            level = len(num_part.split('.'))
            return min(level, 4)  # 最多支持4级标题
        
        # 6. 其他情况，根据上下文判断
        if not self.section_levels:
            return 1
        # 如果前面有章节，返回与前一个相同的级别
        return self.section_levels[-1] if self.section_levels else 1

    def parse_from_file(self, file_path: str) -> PaperContent:
        """
        从文件解析论文
        
        Args:
            file_path: 文件路径
        
        Returns:
            解析后的论文内容对象
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        return self.parse(text)
