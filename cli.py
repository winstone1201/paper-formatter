"""
命令行界面
提供命令行交互方式使用论文排版Agent（生成Word格式）
"""

import argparse
import sys
from pathlib import Path

from paper_formatter.agent import PaperFormatterAgent
from paper_formatter.format_config import JOURNAL_FORMATS


def main():
    parser = argparse.ArgumentParser(
        description='论文排版Agent - 一键将论文转换为符合中文学术论文格式规范的Word文档'
    )
    
    parser.add_argument(
        'input',
        help='输入论文文件路径（.txt）或直接输入文本'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='输出文件路径（.docx），默认为输入文件名.docx',
        default=None
    )
    
    parser.add_argument(
        '-j', '--journal',
        help=f'期刊格式，可选：{", ".join(JOURNAL_FORMATS.keys())}',
        default='default',
        choices=list(JOURNAL_FORMATS.keys())
    )
    
    parser.add_argument(
        '-t', '--text',
        help='直接输入文本而非文件',
        action='store_true'
    )
    
    args = parser.parse_args()
    
    try:
        agent = PaperFormatterAgent(journal_name=args.journal)
        
        if args.text:
            input_text = args.input
            if not args.output:
                args.output = 'formatted_paper.docx'
            
            print(f"正在格式化文本...")
            agent.format_text(input_text, args.output)
            print(f"✓ 格式化完成！输出文件：{args.output}")
            print(f"✓ 使用格式规范：{args.journal}")
        else:
            input_path = Path(args.input)
            if not input_path.exists():
                print(f"错误：文件不存在 - {args.input}")
                sys.exit(1)
            
            if not args.output:
                args.output = input_path.stem + '.docx'
            
            print(f"正在格式化文件：{args.input}")
            agent.format_file(str(input_path), args.output)
            print(f"✓ 格式化完成！输出文件：{args.output}")
            print(f"✓ 使用格式规范：{args.journal}")
        
    except Exception as e:
        print(f"✗ 错误：{str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
