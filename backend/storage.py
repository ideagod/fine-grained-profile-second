"""
JSON 存储封装
负责用户 profile 的持久化存储
"""
import json
import os
from pathlib import Path
from datetime import datetime
from typing import Optional
from backend.models import UserProfile


class JSONStore:
    """JSON 文件存储"""

    def __init__(self, storage_path: str = "frontend/user_data/data_store.json"):
        """
        初始化存储

        Args:
            storage_path: JSON 文件路径
        """
        self.storage_path = Path(storage_path)
        self._ensure_directory()

    def _ensure_directory(self):
        """确保存储目录存在"""
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)

        # 如果文件不存在，创建空文件
        if not self.storage_path.exists():
            self.save_data({})

    def save_profile(self, profile: UserProfile) -> bool:
        """
        保存 profile

        Args:
            profile: 用户 profile

        Returns:
            是否成功
        """
        try:
            data = self.load_data()
            data[profile.id] = profile.model_dump(mode='json')
            self.save_data(data)
            return True
        except Exception as e:
            print(f"保存 profile 失败: {e}")
            return False

    def load_profile(self, profile_id: str) -> Optional[UserProfile]:
        """
        加载 profile

        Args:
            profile_id: Profile ID

        Returns:
            UserProfile 或 None
        """
        try:
            data = self.load_data()
            if profile_id in data:
                return UserProfile(**data[profile_id])
            return None
        except Exception as e:
            print(f"加载 profile 失败: {e}")
            return None

    def load_latest_profile(self) -> Optional[UserProfile]:
        """
        加载最新的 profile

        Returns:
            最新的 UserProfile 或 None
        """
        try:
            data = self.load_data()
            if not data:
                return None

            # 按创建时间排序，返回最新的
            profiles = [
                UserProfile(**profile_data)
                for profile_data in data.values()
            ]
            profiles.sort(key=lambda p: p.created_at, reverse=True)
            return profiles[0] if profiles else None
        except Exception as e:
            print(f"加载最新 profile 失败: {e}")
            return None

    def load_data(self) -> dict:
        """
        加载所有数据

        Returns:
            数据字典
        """
        try:
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            print(f"JSON 文件格式错误: {self.storage_path}")
            return {}

    def save_data(self, data: dict):
        """
        保存数据到文件

        Args:
            data: 要保存的数据字典
        """
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def clear_all(self):
        """清空所有数据"""
        self.save_data({})

    def get_all_profile_ids(self) -> list:
        """
        获取所有 profile ID

        Returns:
            Profile ID 列表
        """
        data = self.load_data()
        return list(data.keys())
