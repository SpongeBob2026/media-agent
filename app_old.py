import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="新媒体内容策划智能体",
    page_icon="🤖",
    layout="wide"
)

PLATFORM_RULES = {
    "抖音": {
        "style": "短、快、有冲突感，适合用痛点开头吸引注意力",
        "script": "短视频脚本",
        "length": "建议视频时长 30—60 秒",
        "title_keywords": ["别再", "普通人也能", "这几个方法", "很多人都忽略了", "看完就懂"]
    },
    "小红书": {
        "style": "真实、生活化、经验分享感强，适合用清单和避坑表达",
        "script": "图文笔记结构",
        "length": "建议正文 300—600 字，搭配 3—6 张图片",
        "title_keywords": ["建议收藏", "亲测有效", "新手必看", "避坑指南", "我的真实经验"]
    },
    "公众号": {
        "style": "逻辑完整、表达正式，适合深度分析和观点输出",
        "script": "文章大纲",
        "length": "建议文章 1200—2000 字",
        "title_keywords": ["为什么", "如何看待", "深度分析", "从这几点看", "背后的逻辑"]
    },
    "B站": {
        "style": "内容结构清晰，适合知识讲解、案例分析和长视频表达",
        "script": "中长视频脚本",
        "length": "建议视频时长 3—8 分钟",
        "title_keywords": ["系统讲清楚", "一次看懂", "完整教程", "从零开始", "保姆级"]
    }
}


def analyze_audience(topic, audience, platform, goal):
    return f"""
目标受众主要是「{audience}」。这类用户在看到「{topic}」相关内容时，通常关注三个方面：
①内容是否与自己的现实生活有关；
②是否能快速获得有用信息；
③表达方式是否清楚、有趣、容易理解。

本次内容发布在「{platform}」平台，内容目标是「{goal}」，因此策划时应突出用户痛点，并把信息拆分成清晰的步骤。
"""


def generate_topics(topic, platform, audience):
    return [
        f"{audience}为什么需要关注「{topic}」？",
        f"关于「{topic}」的三个常见误区",
        f"新手如何快速理解「{topic}」？",
        f"用一个真实场景讲清楚「{topic}」",
        f"「{topic}」的实用方法与操作建议"
    ]


def generate_titles(topic, platform):
    keywords = PLATFORM_RULES[platform]["title_keywords"]
    return [
        f"{keywords[0]}忽视「{topic}」，很多人第一步就做错了",
        f"{keywords[1]}掌握的「{topic}」方法，简单但很实用",
        f"{keywords[2]}：关于「{topic}」你需要知道的重点",
        f"{keywords[3]}，「{topic}」其实可以这样理解",
        f"{keywords[4]}：把「{topic}」讲明白"
    ]


def generate_script(topic, platform, audience, goal):
    if platform == "抖音":
        return f"""
【开头 0—5 秒】
你是不是也遇到过这种情况：想做好「{topic}」，但不知道从哪里开始？

【中间 5—40 秒】
第一，先明确目标。你要知道自己做这件事是为了什么。
第二，找到目标受众。比如这次主要面向「{audience}」。
第三，把复杂内容拆成简单步骤，让用户能快速看懂。

【结尾 40—60 秒】
所以，「{topic}」的关键不是内容越多越好，而是要让用户快速理解并愿意继续看下去。
"""

    if platform == "小红书":
        return f"""
【封面标题】
关于「{topic}」，新手一定要知道的几个重点

【正文结构】
1. 我的真实问题：
一开始接触「{topic}」时，很多人会觉得信息太多，不知道怎么判断。

2. 我的整理方法：
先看目标，再看受众，最后看表达形式。

3. 适合人群：
这篇内容比较适合「{audience}」。

4. 总结：
如果你的目标是「{goal}」，建议先从简单、具体、可操作的内容开始。
"""

    if platform == "公众号":
        return f"""
一、引言
随着新媒体内容生产速度不断加快，「{topic}」已经成为值得关注的内容方向。

二、现状分析
对于「{audience}」而言，相关内容的价值主要体现在信息获取、认知提升和实际应用三个方面。

三、核心观点
要做好「{topic}」，需要从目标定位、受众分析、内容结构和传播方式四个角度展开。

四、具体策略
第一，明确内容目标；
第二，分析用户需求；
第三，设计清晰结构；
第四，根据平台特点优化表达方式。

五、结论
围绕「{topic}」进行内容策划，可以提高内容传播效率，也能增强用户对内容的接受度。
"""

    return f"""
【视频开场】
大家好，今天我们系统讲一讲「{topic}」。

【第一部分：背景】
为什么这个话题重要？因为它和「{audience}」的实际需求密切相关。

【第二部分：核心内容】
我们可以从三个方面理解：
1. 它解决了什么问题；
2. 它适合什么人；
3. 它应该怎样应用。

【第三部分：案例说明】
假设用户的目标是「{goal}」，那么内容就应该围绕实际问题展开，而不是只做概念介绍。

【第四部分：总结】
本期内容的重点是：明确受众、拆分步骤、优化表达。
"""


def generate_caption(topic, platform, audience, goal):
    if platform == "抖音":
        return f"想做好「{topic}」，先别急着堆内容。抓住用户痛点、讲清楚方法，才更容易被看完。适合{audience}参考。#{topic} #新媒体运营 #内容策划"

    if platform == "小红书":
        return f"整理了一份关于「{topic}」的小笔记，适合{audience}参考。内容策划时不要只追求好看，更要让别人看得懂、用得上。#{topic} #小红书运营 #内容创作"

    if platform == "公众号":
        return f"本文围绕「{topic}」展开分析，结合{audience}的实际需求，从内容定位、受众分析和传播策略三个方面进行说明。"

    return f"本期视频系统讲解「{topic}」，适合{audience}观看。希望通过清晰的案例和结构，帮助大家更好理解这个话题。"


def generate_suggestions(topic, platform, audience):
    return [
        f"开头部分要尽快出现「{topic}」相关痛点，避免铺垫过长。",
        f"表达方式要符合「{platform}」平台特点。",
        f"内容要围绕「{audience}」的真实需求展开。",
        "标题可以加入数字、反差、问题或结果，提高点击率。",
        "发布前可以检查内容是否具备清晰结构：痛点—方法—案例—总结。"
    ]


def calculate_score(topic, audience, platform, goal):
    score = 70
    if len(topic) >= 4:
        score += 8
    if audience != "普通用户":
        score += 7
    if goal != "普通宣传":
        score += 6
    if platform in PLATFORM_RULES:
        score += 5
    return min(score, 96)


st.title("🤖 新媒体内容策划智能体")
st.write("输入内容主题、发布平台和目标受众，系统将自动生成选题、标题、脚本、文案和优化建议。")

st.divider()

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input("请输入内容主题", value="大学生如何提高学习效率")
    platform = st.selectbox("请选择发布平台", ["抖音", "小红书", "公众号", "B站"])
    audience = st.text_input("请输入目标受众", value="大学生")

with col2:
    goal = st.selectbox("请选择内容目标", ["涨粉", "科普", "产品宣传", "校园宣传", "活动推广", "普通宣传"])
    tone = st.selectbox("请选择表达风格", ["轻松自然", "正式专业", "真实分享", "幽默有趣"])
    detail = st.slider("内容详细程度", 1, 5, 3)

generate = st.button("生成策划方案 🚀")

if generate:
    st.subheader("一、智能体分析结果")

    rule = PLATFORM_RULES[platform]
    score = calculate_score(topic, audience, platform, goal)

    col3, col4, col5 = st.columns(3)
    col3.metric("推荐平台", platform)
    col4.metric("内容评分", f"{score}/100")
    col5.metric("建议形式", rule["script"])

    st.info(f"平台风格判断：{rule['style']}。{rule['length']}。")

    st.subheader("二、目标受众分析")
    audience_result = analyze_audience(topic, audience, platform, goal)
    st.write(audience_result)

    st.subheader("三、选题方向")
    topics = generate_topics(topic, platform, audience)
    for i, item in enumerate(topics, 1):
        st.write(f"{i}. {item}")

    st.subheader("四、标题生成")
    titles = generate_titles(topic, platform)
    for i, item in enumerate(titles, 1):
        st.write(f"{i}. {item}")

    st.subheader("五、内容脚本")
    script = generate_script(topic, platform, audience, goal)
    st.text_area("脚本内容", script, height=280)

    st.subheader("六、发布文案")
    caption = generate_caption(topic, platform, audience, goal)
    st.text_area("发布文案", caption, height=120)

    st.subheader("七、优化建议")
    suggestions = generate_suggestions(topic, platform, audience)
    for item in suggestions:
        st.write(f"✅ {item}")

    final_text = f"""
新媒体内容策划智能体生成结果
生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

主题：{topic}
平台：{platform}
目标受众：{audience}
内容目标：{goal}
表达风格：{tone}
内容评分：{score}/100

一、受众分析
{audience_result}

二、选题方向
{chr(10).join([str(i+1) + ". " + t for i, t in enumerate(topics)])}

三、标题生成
{chr(10).join([str(i+1) + ". " + t for i, t in enumerate(titles)])}

四、内容脚本
{script}

五、发布文案
{caption}

六、优化建议
{chr(10).join(["- " + s for s in suggestions])}
"""

    st.download_button(
        label="下载生成结果 TXT 文件",
        data=final_text,
        file_name="新媒体内容策划智能体生成结果.txt",
        mime="text/plain"
    )

else:
    st.warning("请填写信息后点击“生成策划方案”。")