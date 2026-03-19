"""
Profile 生成服务
协调 PDF 解析、LLM 调用和存储
"""
import uuid
from datetime import datetime
from backend.models import UserProfile, MaterialInfo
from backend.pdf_parser import PDFParser
from backend.llm import generate_profile_from_chapters
from backend.storage import JSONStore


class ProfileService:
    """Profile 生成服务"""

    def __init__(self, storage_path: str = "frontend/user_data/data_store.json"):
        """
        初始化服务

        Args:
            storage_path: JSON 存储路径
        """
        self.parser = PDFParser()
        self.store = JSONStore(storage_path)

    def generate_profile(self, file_content: bytes, filename: str) -> UserProfile:
        """
        从 PDF 文件生成用户 profile

        Args:
            file_content: PDF 文件二进制内容
            filename: 文件名

        Returns:
            生成的 UserProfile
        """
        # 1. 解析 PDF
        print(f"正在解析 PDF: {filename}...")
        parsed_material = self.parser.parse(file_content, filename)

        # 2. 生成 profile（使用 LLM/Mock）
        print(f"正在生成 profile，共 {len(parsed_material.chapters)} 个章节...")
        chapters = generate_profile_from_chapters(
            parsed_material.chapters,
            filename
        )

        # 3. 构建 UserProfile
        material_info = MaterialInfo(
            filename=filename,
            upload_time=datetime.now(),
            file_size=parsed_material.file_size,
            total_pages=parsed_material.total_pages,
            total_chapters=len(chapters)
        )

        profile = UserProfile(
            id=str(uuid.uuid4()),
            material=material_info,
            chapters=chapters,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        # 4. 保存到存储
        print("正在保存 profile...")
        self.store.save_profile(profile)

        return profile

    def load_latest_profile(self) -> UserProfile | None:
        """
        加载最新的 profile

        Returns:
            最新的 UserProfile 或 None
        """
        return self.store.load_latest_profile()

    def load_profile(self, profile_id: str) -> UserProfile | None:
        """
        加载指定 profile

        Args:
            profile_id: Profile ID

        Returns:
            UserProfile 或 None
        """
        return self.store.load_profile(profile_id)

    def get_all_profiles(self) -> list[str]:
        """
        获取所有 profile ID

        Returns:
            Profile ID 列表
        """
        return self.store.get_all_profile_ids()

    def clear_all_data(self):
        """清空所有数据"""
        self.store.clear_all()
