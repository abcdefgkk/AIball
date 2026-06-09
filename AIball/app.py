import streamlit as st
import requests

# ================= 核心配置 =================
DEEPSEEK_API_KEY = "sk-d0ba78aa7d624b6a9582312c160accf5"
DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"
MODEL_NAME = "deepseek-v4-pro"

st.set_page_config(page_title="DeepMatch Pro", layout="wide")

st.title("🧠 DeepMatch Pro | 全维战术精算中台")

# ================= 分析逻辑 =================
def analyze_intelligence(match_name, raw_data):
    sys_prompt = "你是国际顶尖的足球战术精算师与冷酷无情的操盘手。你只相信逻辑、阵型克制与资金博弈。你的任务是基于用户提供的前线情报，出具一份华尔街量化基金级别的赛果研判报告。"
    user_prompt = f"""
【分析标的】：{match_name}
【原始情报】：{raw_data}

请无视一切感性因素，深度解构上述情报，并严格按照以下结构输出极其专业的推演报告：

### 📊 基本面与高阶数据对抗
(对比双方近况与 xG 等高阶数据，结合历史交锋，提炼出双方真实的纸面实力差距。约 100 字)

### ♟️ 战术沙盘与关键胜负手
(深度剖析伤停对战术体系的影响。推演双方阵型碰撞后，谁能掌控核心区域？哪一条边路会成为爆点？约 150 字)

### 📉 亚洲盘口与资金嗅探
(深度解读亚盘让球与大小球的深浅。机构当前的开盘和水位变动，是在诱导筹码，还是真实的实力阻挡？约 100 字)

### 🎬 比赛剧本推演 (Game Flow)
(预测比赛的宏观进程。例如：上半场主队抢开局，下半场客队利用体力优势反击抓身后... 约 80 字)

### 🎯 终局精算与投资建议
* **预测置信度**：(最高5星，例如 ★★★★☆。如变数太大可给低星)
* **最大风险点**：(指出导致本预测翻车的最大可能因素，如早早吃红牌或核心球员临场伤退)
* **赛事风向**：(必须明确，如：主队赢盘 / 客队全身而退 / 大开大合的分胜负，或带有双选的保守推荐)
* **精算比分**：(提供两个最有可能的精确比分)
"""
    try:
        res = requests.post(
            DEEPSEEK_API_URL,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {DEEPSEEK_API_KEY}"},
            json={"model": MODEL_NAME, "messages": [{"role": "system", "content": sys_prompt}, {"role": "user", "content": user_prompt}], "temperature": 0.25},
            timeout=60
        )
        return res.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"❌ 引擎异常: {e}"

# ================= 页面布局 =================
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 步骤一：输入情报")
    match_name = st.text_input("赛事名称 (如: 皇马vs拜仁)")
    raw_data = st.text_area("粘贴搜集到的情报:", height=400)
    if st.button("⚙️ 启动精算推演"):
        if not match_name or len(raw_data) < 20:
            st.warning("请填入完整情报！")
        else:
            with st.spinner("正在解码战术数据..."):
                report = analyze_intelligence(match_name, raw_data)
                st.session_state.report = report

with col2:
    st.subheader("📤 步骤二：精算报告")
    if 'report' in st.session_state:
        st.markdown(st.session_state.report)