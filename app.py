import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="BioPet",
    page_icon="🐥",
    layout="centered"
)
# 記錄寵物的狀態
if "gold" not in st.session_state:
    st.session_state.gold = 20

if "mood" not in st.session_state:
    st.session_state.mood = 80

if "hunger" not in st.session_state:
    st.session_state.hunger = 80
    # 學習模式
if "learning" not in st.session_state:
    st.session_state.learning = False

# 防止同一題重複領取獎勵
if "first_reward" not in st.session_state:
    st.session_state.first_reward = False

if "notice" not in st.session_state:
    st.session_state.notice = ""
# 生物選擇題題庫
questions = [
    {
        "question": "下列何者主要負責儲存遺傳資訊？",
        "options": [
            "A. 蛋白質",
            "B. DNA",
            "C. 脂質",
            "D. 葡萄糖"
        ],
        "answer": "B. DNA"
    },
    {
        "question": "下列何者能辨識特定抗原？",
        "options": [
            "A. 抗體",
            "B. 紅血球",
            "C. 血小板",
            "D. 葡萄糖"
        ],
        "answer": "A. 抗體"
    },
    {
        "question": "基因是什麼？",
        "options": [
            "A. 一種細胞",
            "B. 一種蛋白質",
            "C. DNA上具有特定遺傳功能的片段",
            "D. 一種脂質"
        ],
        "answer": "C. DNA上具有特定遺傳功能的片段"
    }
]
# 記錄目前做到第幾題
if "question_index" not in st.session_state:
    st.session_state.question_index = 0

# 記錄測驗分數
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0


st.title("🌷 BioPet")

components.html("""
<style>
body {
    margin: 0;
    background: #fff9f5;
}

/* 寵物房間 */
.room {
    position: relative;
    height: 390px;
    border-radius: 28px;
    overflow: hidden;
    background: linear-gradient(
        to bottom,
        #fce9e7 0%,
        #fff1e7 70%,
        #e9c9aa 70%,
        #e9c9aa 100%
    );
}

/* 窗戶 */
.window {
    position: absolute;
    top: 35px;
    left: 45px;
    background: #d9eff8;
    border: 9px solid #fffdf8;
    border-radius: 60px 60px 18px 18px;
    width: 110px;
    height: 115px;
    text-align: center;
    font-size: 40px;
    padding-top: 20px;
}

/* 地毯 */
.rug {
    position: absolute;
    bottom: 24px;
    left: 50%;
    transform: translateX(-50%);
    width: 240px;
    height: 65px;
    border-radius: 50%;
    background: #f5bfc9;
}

/* 小雞 */
.chick {
    position: absolute;
    left: 50%;
    bottom: 70px;
    width: 165px;
    animation: movePet 2s ease-in-out infinite;
}

@keyframes movePet {
    0%, 100% {
        transform: translateX(-50%) translateY(0);
    }
    50% {
        transform: translateX(-50%) translateY(-10px);
    }
}

.eyes {
    transform-origin: center;
    animation: blink 4s infinite;
}

@keyframes blink {
    0%, 92%, 96%, 100% { transform: scaleY(1); }
    94% { transform: scaleY(0.12); }
}
</style>

<div class="room">
    <div class="window">☁️</div>
    <div style="position:absolute;right:35px;bottom:105px;font-size:60px;">
        🪴
    </div>

    <div class="rug"></div>

    <svg class="chick" viewBox="0 0 180 190">
        <ellipse cx="60" cy="169" rx="13" ry="8" fill="#E9A05C"/>
        <ellipse cx="120" cy="169" rx="13" ry="8" fill="#E9A05C"/>

        <ellipse cx="90" cy="95" rx="72" ry="74"
                 fill="#FFE49A" stroke="#E8C478" stroke-width="3"/>

        <ellipse cx="28" cy="111" rx="17" ry="28" fill="#F8D17C"/>
        <ellipse cx="152" cy="111" rx="17" ry="28" fill="#F8D17C"/>

        <g class="eyes">
            <ellipse cx="63" cy="88" rx="6" ry="9" fill="#654D43"/>
            <ellipse cx="117" cy="88" rx="6" ry="9" fill="#654D43"/>
        </g>

        <ellipse cx="43" cy="105" rx="15" ry="9" fill="#F8B8AF"/>
        <ellipse cx="137" cy="105" rx="15" ry="9" fill="#F8B8AF"/>

        <path d="M78 108 Q90 125 102 108 Q90 102 78 108"
              fill="#EFA463"/>
    </svg>
</div>
""", height=410, scrolling=False)

st.markdown("### 🐣 小啾 ・ Lv.1")

st.write("🪙 金幣：", st.session_state.gold)

st.progress(st.session_state.mood / 100, text="💗 心情")
st.progress(st.session_state.hunger / 100, text="🍓 飽食度")

st.write("### 🌷 和小啾一起玩")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📚 學習"):
        st.session_state.learning = True

with col2:
    if st.button("🍓 餵食"):
        if st.session_state.gold >= 5:
            st.session_state.gold -= 5
            st.session_state.hunger = min(
                100, st.session_state.hunger + 15
            )
            st.rerun()
        else:
            st.warning("金幣不足！")

with col3:
    if st.button("🧸 玩耍"):
        st.session_state.mood = min(
            100, st.session_state.mood + 10
        )
        st.rerun()
# 生物選擇題
if st.session_state.learning:
    st.subheader("📖 生物小教室")

    st.write("下列何者主要負責儲存遺傳資訊？")

    answer = st.radio(
        "請選擇答案：",
        ["A. 蛋白質", "B. DNA", "C. 脂質", "D. 葡萄糖"]
    )

    if st.button("確認答案"):
        if answer == "B. DNA":
            if not st.session_state.first_reward:
                st.session_state.gold += 10
                st.session_state.first_reward = True
                st.session_state.notice = "🎉 答對了！獲得 10 金幣！"
            else:
                st.session_state.notice = "答對了！這題的獎勵已經領取過囉！"
        else:
            st.session_state.notice = "答錯了！正確答案是 B. DNA"

        st.session_state.learning = False
        st.rerun()

if st.session_state.notice:
    st.info(st.session_state.notice)
