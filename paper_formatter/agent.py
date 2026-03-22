"""
论文排版Agent主模块
提供一键排版功能（生成Word格式）
"""

from .parser import PaperParser
from .formatter import WordFormatter
from .format_config import get_format


class PaperFormatterAgent:
    """论文排版Agent"""

    def __init__(self, journal_name: str = "default"):
        """
        初始化Agent
        
        Args:
            journal_name: 期刊名称，用于选择格式规范
        """
        self.parser = PaperParser()
        self.format_config = get_format(journal_name)
        self.formatter = WordFormatter(self.format_config)

    def format_text(self, text: str, output_path: str) -> str:
        """
        格式化文本论文
        
        Args:
            text: 论文文本内容
            output_path: 输出文件路径（.docx）
        
        Returns:
            输出文件路径
        """
        content = self.parser.parse(text)
        self.formatter.save(output_path, content)
        return output_path

    def format_file(self, input_path: str, output_path: str) -> str:
        """
        格式化文件论文
        
        Args:
            input_path: 输入文件路径
            output_path: 输出文件路径（.docx）
        
        Returns:
            输出文件路径
        """
        content = self.parser.parse_from_file(input_path)
        self.formatter.save(output_path, content)
        return output_path

    def set_journal(self, journal_name: str):
        """
        设置期刊格式
        
        Args:
            journal_name: 期刊名称
        """
        self.format_config = get_format(journal_name)
        self.formatter = WordFormatter(self.format_config)
