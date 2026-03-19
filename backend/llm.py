"""
LLM 调用模块
使用 LangChain 管理 prompt templates，并提供 mock 实现
"""
import random
import re
from typing import List
from langchain_core.prompts import ChatPromptTemplate
from backend.models import Chapter, ParsedChapter


# LangChain Prompt Templates
PROFILE_GENERATION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "你是一个专业的学习分析专家，擅长分析教材内容并生成学习 profile。"),
    ("human", """请分析以下教材章节，生成学习 profile：

教材名称：{filename}
章节标题：{chapter_title}
章节内容：{content}

请为该章节生成：
1. 掌握程度 (0-100 的数值)
2. 学习达成度 (基础/进阶/精通)
3. 核心知识点 (2-4 个关键词)

输出格式：
掌握程度：<数值>
达成度：<基础/进阶/精通>
核心知识点：<关键词1>, <关键词2>, <关键词3>
""")
])


class MockLLMGenerator:
    """
    Mock LLM 生成器
    基于章节内容生成模拟的 profile 数据

    未来可以替换为真实 LLM 调用：
    - 使用 LangChain 的 ChatOpenAI 或 ChatAnthropic
    - 或使用其他兼容 OpenAI API 的服务
    """

    def __init__(self):
        """初始化 mock LLM"""
        self.prompt_template = PROFILE_GENERATION_PROMPT

    def generate_chapter_profile(self, parsed_chapter: ParsedChapter, filename: str) -> Chapter:
        """
        为单个章节生成 profile

        Args:
            parsed_chapter: 解析后的章节数据
            filename: 文件名

        Returns:
            Chapter: 生成章节 profile
        """
        # 使用 LangChain prompt template 格式化输入
        # (当前 mock 版本不真正调用 LLM，但展示如何使用 template)
        prompt_value = self.prompt_template.format_messages(
            filename=filename,
            chapter_title=parsed_chapter.title,
            content=parsed_chapter.content[:200]
        )

        # Mock 生成逻辑（基于实际内容生成合理的数据）
        mastery_level = self._mock_mastery_level(parsed_chapter)
        achievement_level = self._mock_achievement_level(mastery_level)
        key_points = self._mock_key_points(parsed_chapter.content)

        return Chapter(
            title=parsed_chapter.title,
            mastery_level=mastery_level,
            achievement_level=achievement_level,
            key_points=key_points,
            content_summary=parsed_chapter.content[:100] + "..."
        )

    def _mock_mastery_level(self, chapter: ParsedChapter) -> float:
        """
        生成模拟的掌握程度

        基于章节内容长度生成一个合理的数值
        """
        base_score = random.uniform(40, 95)

        # 内容越长，基础分数越高
        content_factor = min(len(chapter.content) / 500, 1.0) * 10

        return round(min(base_score + content_factor, 100), 1)

    def _mock_achievement_level(self, mastery_level: float) -> str:
        """
        根据掌握程度确定达成度
        """
        if mastery_level < 60:
            return "基础"
        elif mastery_level < 80:
            return "进阶"
        else:
            return "精通"

    def _mock_key_points(self, content: str) -> List[str]:
        """
        从内容中提取关键词作为核心知识点

        简单实现：提取较长的高频词
        """
        # 移除标点符号
        clean_content = re.sub(r'[^\w\s\u4e00-\u9fff]', ' ', content)

        # 分词（简单按空格和中文分词）
        words = re.findall(r'[\u4e00-\u9fff]{2,4}|[a-zA-Z]{3,}', clean_content)

        # 统计词频
        word_count = {}
        for word in words:
            if len(word) >= 2:
                word_count[word] = word_count.get(word, 0) + 1

        # 取前 4 个高频词
        sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
        key_points = [word for word, count in sorted_words[:4]]

        # 如果没有提取到关键词，使用默认值
        if not key_points:
            key_points = ["基础概念", "核心原理", "实践应用", "案例分析"]

        return key_points


def generate_profile_from_chapters(
    parsed_chapters: List[ParsedChapter],
    filename: str
) -> List[Chapter]:
    """
    从解析的章节列表生成 profile

    这是主要的入口函数，未来可以在这里替换为真实 LLM 调用

    Args:
        parsed_chapters: 解析后的章节列表
        filename: 文件名

    Returns:
        生成的章节 profile 列表
    """
    generator = MockLLMGenerator()
    return [
        generator.generate_chapter_profile(chapter, filename)
        for chapter in parsed_chapters
    ]


# 真实 LLM 调用示例（供未来参考）
"""
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
import os

def create_real_llm():
    # 使用 OpenAI
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    # 或使用 Anthropic
    llm = ChatAnthropic(
        model="claude-3-5-sonnet-20241022",
        temperature=0.7,
        api_key=os.getenv("ANTHROPIC_API_KEY")
    )

    return llm

async def generate_with_real_llm(parsed_chapter: ParsedChapter, filename: str) -> Chapter:
    llm = create_real_llm()
    prompt = PROFILE_GENERATION_PROMPT.format_messages(
        filename=filename,
        chapter_title=parsed_chapter.title,
        content=parsed_chapter.content
    )
    response = await llm.ainvoke(prompt)
    # 解析 response 并返回 Chapter 对象
    ...
"""
