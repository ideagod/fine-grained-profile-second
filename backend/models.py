"""
数据模型定义
使用 Pydantic 定义 profile、章节、教材等数据结构
"""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class Chapter(BaseModel):
    """章节数据模型"""
    title: str = Field(description="章节标题")
    mastery_level: float = Field(description="掌握程度 (0-100)", ge=0, le=100)
    achievement_level: str = Field(description="学习达成度: 基础/进阶/精通")
    key_points: List[str] = Field(description="核心知识点列表", default_factory=list)
    content_summary: Optional[str] = Field(description="章节内容摘要", default=None)


class MaterialInfo(BaseModel):
    """教材信息"""
    filename: str = Field(description="文件名")
    upload_time: datetime = Field(description="上传时间", default_factory=datetime.now)
    file_size: int = Field(description="文件大小（字节）")
    total_pages: Optional[int] = Field(description="PDF 总页数", default=None)
    total_chapters: int = Field(description="章节数量", default=0)


class UserProfile(BaseModel):
    """用户学习 Profile"""
    id: str = Field(description="Profile ID")
    material: MaterialInfo = Field(description="教材信息")
    chapters: List[Chapter] = Field(description="章节列表", default_factory=list)
    created_at: datetime = Field(description="创建时间", default_factory=datetime.now)
    updated_at: datetime = Field(description="更新时间", default_factory=datetime.now)

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ParsedChapter(BaseModel):
    """解析出的原始章节数据"""
    title: str
    content: str
    page_start: Optional[int] = None


class ParsedMaterial(BaseModel):
    """解析出的教材数据"""
    filename: str
    file_size: int
    total_pages: int
    chapters: List[ParsedChapter]
