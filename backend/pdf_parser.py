"""
PDF 解析器
使用 PyPDF2 读取 PDF 并提取章节信息
"""
import re
import io
from typing import List
from PyPDF2 import PdfReader
from backend.models import ParsedChapter, ParsedMaterial


class PDFParser:
    """PDF 解析器"""

    # 章节标题的正则模式（支持中英文）
    CHAPTER_PATTERNS = [
        r'^第[一二三四五六七八九十百零\d]+章\s*',  # 第X章
        r'^Chapter\s+\d+',  # Chapter X
        r'^第[一二三四五六七八九十百零\d]+节\s*',  # 第X节
        r'^\d+\.\s+[^\n]+',  # 1. 标题
        r'^[一二三四五六七八九十百零]+[\s\t、\.]',  # 一、标题
    ]

    def __init__(self):
        """初始化解析器"""
        self.chapter_regex = re.compile('|'.join(self.CHAPTER_PATTERNS), re.MULTILINE)

    def parse(self, file_content: bytes, filename: str) -> ParsedMaterial:
        """
        解析 PDF 文件

        Args:
            file_content: PDF 文件的二进制内容
            filename: 文件名

        Returns:
            ParsedMaterial: 解析结果
        """
        # 读取 PDF
        pdf_file = io.BytesIO(file_content)
        reader = PdfReader(pdf_file)
        total_pages = len(reader.pages)
        file_size = len(file_content)

        # 提取所有页面的文本
        all_text = ""
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                all_text += text + "\n\n"

        # 解析章节
        chapters = self._extract_chapters(all_text)

        return ParsedMaterial(
            filename=filename,
            file_size=file_size,
            total_pages=total_pages,
            chapters=chapters
        )

    def _extract_chapters(self, text: str) -> List[ParsedChapter]:
        """
        从文本中提取章节

        Args:
            text: 完整的 PDF 文本

        Returns:
            章节列表
        """
        chapters = []
        lines = text.split('\n')

        current_chapter_title = "引言/概述"
        current_content = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # 检查是否是章节标题
            if self._is_chapter_title(line):
                # 保存当前章节
                if current_content:
                    content = ' '.join(current_content)[:500]  # 限制长度
                    chapters.append(ParsedChapter(
                        title=current_chapter_title,
                        content=content
                    ))

                # 开始新章节
                current_chapter_title = line
                current_content = []
            else:
                current_content.append(line)

        # 保存最后一个章节
        if current_content:
            content = ' '.join(current_content)[:500]
            chapters.append(ParsedChapter(
                title=current_chapter_title,
                content=content
            ))

        # 如果没有找到章节，创建一个默认章节
        if not chapters:
            chapters.append(ParsedChapter(
                title="全文",
                content=text[:1000] if text else "无法提取文本内容"
            ))

        return chapters

    def _is_chapter_title(self, line: str) -> bool:
        """
        判断一行是否是章节标题

        Args:
            line: 文本行

        Returns:
            是否是章节标题
        """
        # 使用正则匹配
        if self.chapter_regex.match(line):
            return True

        # 检查是否全大写（可能是英文标题）
        if line.isupper() and len(line) < 50:
            return True

        # 检查是否是数字编号
        if re.match(r'^\d+[\s\.]', line):
            return True

        return False
