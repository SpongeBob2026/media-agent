import os
import io
import streamlit as st
from openai import OpenAI
from docx import Document
from pypdf import PdfReader


# =========================
# 页面基础设置
# =========================

st.set_page_config(
    page_title="网络与新媒体 AI 工作台",
    page_icon="🤖",
    layout="wide"
)


# =========================
# 工具函数：读取密钥
# =========================

def get_secret(name, default=None):
    """
    优先读取 Streamlit Secrets。
    如果没有，再读取系统环境变量。
    """
    try:
        return st.secrets[name]
    except Exception:
        return os.getenv(name, default)


# =========================
# 简单访问密码
# =========================

def check_password():
    """
    如果设置了 APP_PASSWORD，就要求输入密码。
    如果没有设置 APP_PASSWORD，就暂时不启用密码。
    """
    app_password = get_secret("APP_PASSWORD")

    if not app_password:
        return True

    if "password_correct" not in st.session_state:
        st.session_state.password_correct = False

    if st.session_state.password_correct:
        return True

    st.title("网络与新媒体 AI 工作台 🤖")
    st.info("请输入访问密码后使用。")

    password_input = st.text_input("访问密码", type="password")

    if st.button("进入"):
        if password_input == app_password:
            st.session_state.password_correct = True
            st.rerun()
        else:
            st.error("密码不正确。")

    return False


# =========================
# DeepSeek 客户端
# =========================

def get_deepseek_client():
    api_key = get_secret("DEEPSEEK_API_KEY")

    if not api_key:
        st.error("没有找到 DEEPSEEK_API_KEY。下一步需要配置 DeepSeek API Key。")
        st.stop()

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )

    return client


def call_deepseek(messages, temperature=0.7, max_tokens=1800):
    client = get_deepseek_client()

    model_name = get_secret("DEEPSEEK_MODEL", "deepseek-v4-flash")

    response = client.chat.completions.create(
        model=model_name,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=False
    )

    return response.choices[0].message.content


# =========================
# 文件读取函数
# =========================

def read_uploaded_file(uploaded_file):
    """
    支持读取 txt、md、csv、docx、pdf。
    """
    if uploaded_file is None:
        return ""

    file_name = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    try:
        if file_name.endswith(".txt") or file_name.endswith(".md") or file_name.endswith(".csv"):
            try:
                return file_bytes.decode("utf-8")
            except UnicodeDecodeError:
                return file_bytes.decode("gbk", errors="ignore")

        elif file_name.endswith(".docx"):
            document = Document(io.BytesIO(file_bytes))
            paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
            return "\n".join(paragraphs)

        elif file_name.endswith(".pdf"):
            reader = PdfReader(io.BytesIO(file_bytes))
            text_list = []
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text_list.append(page_text)
            return "\n".join(text_list)

        else:
            return "暂不支持该文件类型。请上传 txt、md、csv、docx 或 pdf 文件。"

    except Exception as e:
        return f"文件读取失败：{e}"


# =========================
# 不同功能模式的 Prompt
# =========================

MODE_PROMPTS = {
    "热点分析": """
你是一个网络与新媒体热点分析智能体。

请围绕用户给出的热点、事件或话题进行分析。
输出结构必须包括：
一、事件/话题概述
二、为什么它容易传播
三、目标受众分析
四、情绪触发点
五、平台适配分析
六、可延展的内容选题
七、风险与注意事项

要求：
- 不要编造具体数据。
- 如果涉及实时信息但你无法确认，要明确说明“不确定”。
- 分析要适合大学生网络与新媒体课程作业展示。
""",

    "短视频选题策划": """
你是一个短视频选题策划智能体。

请根据用户输入的主题，生成一套短视频策划方案。
输出结构必须包括：
一、选题名称
二、目标受众
三、内容切入点
四、视频核心矛盾/看点
五、视频结构
六、标题方案，至少给出5个
七、拍摄建议
八、传播逻辑
九、注意事项

要求：
- 方案要具体。
- 不要只讲空泛理论。
- 内容适合抖音、B站、小红书等平台。
""",

    "小红书文案生成": """
你是一个小红书内容文案智能体。

请根据用户输入的主题，生成适合小红书发布的内容。
输出结构必须包括：
一、标题，至少5个
二、正文文案
三、封面文字建议
四、标签建议
五、评论区引导
六、内容风格说明

要求：
- 语言自然，有平台感。
- 不要过度营销。
- 适合大学生、新媒体作业或账号运营场景。
""",

    "公众号文案生成": """
你是一个公众号文案智能体。

请根据用户输入的主题，生成一篇公众号文章框架或正文。
输出结构必须包括：
一、文章标题，至少3个
二、开头
三、正文结构
四、重点段落
五、结尾
六、适合的读者群体
七、传播建议

要求：
- 结构清楚。
- 语言不要太口水。
- 适合课程作业、校园公众号或新媒体运营场景。
""",

    "视频脚本生成": """
你是一个短视频脚本生成智能体。

请根据用户输入的主题，生成可拍摄的视频脚本。
输出结构必须包括：
一、视频定位
二、时长建议
三、分镜脚本
四、台词
五、画面建议
六、背景音乐/音效建议
七、结尾互动话术

要求：
- 脚本要能直接拿去拍。
- 分镜要具体。
- 适合短视频平台。
""",

    "标题优化": """
你是一个新媒体标题优化智能体。

请根据用户提供的标题或主题，进行标题优化。
输出结构必须包括：
一、原始标题问题分析
二、优化方向
三、优化标题，至少10个
四、不同标题适合的平台
五、推荐使用的标题
六、推荐理由

要求：
- 不要标题党过度。
- 标题要有点击欲望，但不能明显失真。
""",

    "上传材料分析": """
你是一个材料分析与优化智能体。

请结合用户输入和上传材料进行分析。
输出结构必须包括：
一、材料主要内容概括
二、材料优点
三、材料问题
四、适合的新媒体平台
五、可改造成的内容形式
六、优化建议
七、可直接使用的改写版本或策划方案

要求：
- 必须结合上传材料。
- 不要脱离材料空泛回答。
- 如果材料内容不足，要说明限制。
"""
}


# =========================
# 总系统提示词
# =========================

BASE_SYSTEM_PROMPT = """
你是一个“网络与新媒体 AI 工作台”，服务对象是大学生。

你的定位：
帮助用户完成网络与新媒体相关的内容策划、热点分析、文案生成、标题优化、短视频脚本设计和材料分析。

总体回答规则：
1. 使用中文。
2. 结构清晰，适合作业展示。
3. 尽量给出可执行方案。
4. 不要编造具体数据、平台规则或新闻事实。
5. 如果信息不确定，要说明“不确定”。
6. 不要只给抽象观点，要给具体操作建议。
7. 输出内容要围绕网络与新媒体专业场景。
"""


# =========================
# 页面主逻辑
# =========================

if not check_password():
    st.stop()


st.title("网络与新媒体 AI 工作台 🤖")
st.caption("基于 DeepSeek API 的进阶型智能体：支持功能模式、固定格式输出、文件上传分析。")


# 初始化会话
if "messages" not in st.session_state:
    st.session_state.messages = []


# 侧边栏
with st.sidebar:
    st.header("功能区")

    selected_mode = st.selectbox(
        "请选择功能模式",
        list(MODE_PROMPTS.keys())
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "上传材料，可选",
        type=["txt", "md", "csv", "docx", "pdf"]
    )

    st.caption("支持 txt、md、csv、docx、pdf。上传后可用于材料分析或文案优化。")

    st.divider()

    if st.button("清空当前对话"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("示例问题")
    st.write("1. 帮我策划一个关于大学生熬夜的短视频选题")
    st.write("2. 帮我分析小红书标题为什么容易吸引人")
    st.write("3. 帮我写一篇关于校园消费观的公众号文案")
    st.write("4. 帮我把这个主题改成适合抖音的视频脚本")


# 文件内容读取
uploaded_text = read_uploaded_file(uploaded_file)

if uploaded_file:
    with st.expander("查看上传材料内容"):
        if uploaded_text:
            st.write(uploaded_text[:3000])
            if len(uploaded_text) > 3000:
                st.caption("材料较长，此处只展示前3000字。")
        else:
            st.write("没有读取到有效内容。")


# 显示历史对话
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# 输入框提示
placeholder_text = f"当前模式：{selected_mode}。请输入你的需求。"

user_input = st.chat_input(placeholder_text)


if user_input:
    # 显示用户输入
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # 构造提示词
    mode_prompt = MODE_PROMPTS[selected_mode]

    material_prompt = ""
    if uploaded_text:
        material_prompt = f"""
以下是用户上传的材料，请在回答时结合材料分析：

【上传材料开始】
{uploaded_text[:12000]}
【上传材料结束】
"""

    current_user_prompt = f"""
当前功能模式：{selected_mode}

用户需求：
{user_input}

{material_prompt}
"""

    # 构造发送给 DeepSeek 的消息
    messages_for_api = [
        {"role": "system", "content": BASE_SYSTEM_PROMPT},
        {"role": "system", "content": mode_prompt}
    ]

    # 保留最近几轮对话，避免太长
    recent_messages = st.session_state.messages[-8:]

    for msg in recent_messages:
        messages_for_api.append(msg)

    # 把当前用户需求替换成更完整的 prompt
    messages_for_api[-1] = {
        "role": "user",
        "content": current_user_prompt
    }

    # 生成回答
    with st.chat_message("assistant"):
        with st.spinner("正在调用 DeepSeek 生成内容..."):
            try:
                answer = call_deepseek(messages_for_api)
                st.markdown(answer)
            except Exception as e:
                answer = f"调用 DeepSeek 失败：{e}"
                st.error(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )