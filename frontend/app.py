"""
Streamlit 应用入口
"""
import streamlit as st
import sys
from pathlib import Path

# 添加项目根目录到 Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 配置页面
st.set_page_config(
    page_title="教材学习 Profile 生成器",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义 CSS 样式
st.markdown("""
<style>
    /* 主容器样式 */
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }

    /* 指标卡片样式 */
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    /* 章节展开框样式 */
    .chapter-expander {
        border: 1px solid #ddd;
        border-radius: 8px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# 导入并渲染主页面
from frontend.pages import render_home_page

if __name__ == "__main__":
    render_home_page()
