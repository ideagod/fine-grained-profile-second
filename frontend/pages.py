"""
Streamlit 主页面逻辑
处理用户交互：上传、生成、展示
"""
import streamlit as st
from backend.profile_service import ProfileService
from frontend.components import display_profile, display_empty_state


def render_home_page():
    """渲染主页"""
    st.title("📚 教材学习 Profile 生成器")
    st.write("上传教材 PDF，自动生成学习 profile，分析章节掌握程度和核心知识点")

    # 初始化 session state
    if 'profile' not in st.session_state:
        st.session_state.profile = None
    if 'uploaded_file' not in st.session_state:
        st.session_state.uploaded_file = None

    # 初始化服务
    service = ProfileService()

    # 侧边栏 - 操作区
    with st.sidebar:
        st.header("⚙️ 操作")

        # 上传 PDF
        uploaded_file = st.file_uploader(
            "上传教材 PDF",
            type=['pdf'],
            help="支持包含章节结构的 PDF 文件"
        )

        # 如果上传了新文件，更新 session state
        if uploaded_file is not None and uploaded_file != st.session_state.uploaded_file:
            st.session_state.uploaded_file = uploaded_file
            st.session_state.profile = None  # 清空之前的 profile
            st.success(f"已上传: {uploaded_file.name}")

        # 生成按钮
        if st.session_state.uploaded_file is not None:
            if st.button("🚀 生成 Profile", type="primary", use_container_width=True):
                with st.spinner("正在分析教材并生成 profile..."):
                    try:
                        # 读取文件内容
                        file_content = st.session_state.uploaded_file.read()
                        filename = st.session_state.uploaded_file.name

                        # 生成 profile
                        profile = service.generate_profile(file_content, filename)

                        # 保存到 session state
                        st.session_state.profile = profile

                        st.success("✅ Profile 生成成功！")
                    except Exception as e:
                        st.error(f"❌ 生成失败: {str(e)}")
                        st.error("请检查 PDF 文件格式是否正确")

        st.divider()

        # 数据管理
        st.subheader("💾 数据管理")

        # 显示历史记录数量
        profile_count = len(service.get_all_profiles())
        st.metric("历史记录", profile_count)

        if st.button("🗑️ 清空所有数据", use_container_width=True):
            if st.session_state.get('confirm_clear', False):
                service.clear_all_data()
                st.session_state.profile = None
                st.session_state.uploaded_file = None
                st.session_state.confirm_clear = False
                st.success("已清空所有数据")
                st.rerun()
            else:
                st.session_state.confirm_clear = True
                st.warning("再次点击确认清空")

        st.divider()

        # 说明
        st.caption("💡 提示")
        st.caption("- 支持 PDF 格式教材")
        st.caption("- 自动识别章节结构")
        st.caption("- 数据保存在本地")

    # 主内容区 - 展示结果
    if st.session_state.profile is not None:
        display_profile(st.session_state.profile)
    else:
        # 尝试加载最新的 profile
        latest_profile = service.load_latest_profile()
        if latest_profile is not None:
            st.info("📂 加载了历史 profile，你可以上传新文件重新生成")
            display_profile(latest_profile)
        else:
            display_empty_state()
