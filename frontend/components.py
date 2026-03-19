"""
Streamlit UI 组件
负责展示 profile 和教材信息
"""
import streamlit as st
from backend.models import UserProfile


def display_material_info(profile: UserProfile):
    """
    显示教材信息

    Args:
        profile: 用户 profile
    """
    st.subheader("📚 教材信息")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("文件名", profile.material.filename[:20] + "..." if len(profile.material.filename) > 20 else profile.material.filename)

    with col2:
        st.metric("章节数", profile.material.total_chapters)

    with col3:
        st.metric("页数", profile.material.total_pages or "N/A")

    with col4:
        st.metric("上传时间", profile.material.upload_time.strftime("%Y-%m-%d %H:%M"))

    st.divider()


def display_chapter_profile(chapter, index: int):
    """
    显示单个章节的 profile

    Args:
        chapter: 章节数据
        index: 章节索引
    """
    with st.expander(f"第 {index + 1} 章: {chapter.title}", expanded=True):
        col1, col2, col3 = st.columns(3)

        # 掌握程度
        with col1:
            mastery_color = "🟢" if chapter.mastery_level >= 80 else "🟡" if chapter.mastery_level >= 60 else "🔴"
            st.metric(
                mastery_color + " 掌握程度",
                f"{chapter.mastery_level:.1f}%",
                delta=None,
                help="知识点的掌握百分比"
            )

        # 学习达成度
        with col2:
            achievement_emoji = {
                "精通": "🌟",
                "进阶": "📈",
                "基础": "📚"
            }.get(chapter.achievement_level, "📖")
            st.metric(
                achievement_emoji + " 达成度",
                chapter.achievement_level,
                help="学习水平评估"
            )

        # 知识点数量
        with col3:
            st.metric(
                "🔑 知识点",
                f"{len(chapter.key_points)} 个",
                help="核心知识点数量"
            )

        # 核心知识点
        st.write("**核心知识点:**")
        for point in chapter.key_points:
            st.markdown(f"- {point}")

        # 内容摘要（如果有）
        if chapter.content_summary:
            with st.expander("查看内容摘要"):
                st.write(chapter.content_summary)


def display_profile(profile: UserProfile):
    """
    显示完整的 profile

    Args:
        profile: 用户 profile
    """
    st.title("📊 学习 Profile")
    st.write(f"生成时间: {profile.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

    display_material_info(profile)

    st.subheader("📖 章节学习情况")
    for i, chapter in enumerate(profile.chapters):
        display_chapter_profile(chapter, i)


def display_empty_state():
    """显示空状态提示"""
    st.info("👈 请上传一本教材 PDF，然后点击「生成 Profile」按钮")
