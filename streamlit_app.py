# app.py

import streamlit as st
import time

# -----------------------------------
# 페이지 설정
# -----------------------------------
st.set_page_config(
    page_title="어버이날 이벤트",
    page_icon="💌",
    layout="centered"
)

# -----------------------------------
# 세션 상태 초기화
# -----------------------------------
defaults = {
    "page": "intro",
    "question_index": 0,
    "answers": [],
    "typed_guide": False,
    "typed_final": False,
    "show_letter": False,
    "letter_typed": False,
    "show_gift": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# -----------------------------------
# CSS
# -----------------------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to bottom, #fffaf5, #ffeef2);
}

.block-container {
    max-width: 720px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* 말풍선 */
.bubble {
    background-color: white;
    padding: 28px;
    border-radius: 25px;
    font-size: 28px;
    font-weight: 600;
    color: #444;
    text-align: center;
    line-height: 1.7;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    margin-bottom: 40px;
}

/* 질문 카드 */
.question-box {
    background-color: white;
    padding: 35px;
    border-radius: 25px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    margin-top: 20px;
    margin-bottom: 30px;
}

/* 작은 태그 */
.mini-tag {
    background: #fff0f3;
    padding: 10px 18px;
    border-radius: 15px;
    display: inline-block;
    font-size: 18px;
    margin-bottom: 15px;
    color: #555;
    font-weight: 600;
}

/* 선물상자 */
.gift {
    font-size: 130px;
    text-align: center;
    animation: bounce 1.5s infinite;
    margin-bottom: 20px;
}

@keyframes bounce {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-15px);
    }
}

/* 버튼 */
.stButton > button {
    width: 100%;
    height: 60px;
    border-radius: 18px;
    border: none;
    background-color: #ffb6b9;
    color: white;
    font-size: 22px;
    font-weight: bold;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #ff9aa2;
    color: white;
    transform: scale(1.03);
}

/* 진행도 */
.progress-text {
    text-align:center;
    font-size:18px;
    color:#666;
    margin-top:10px;
    margin-bottom:25px;
}

/* 감성 멘트 */
.small-message {
    text-align:center;
    color:#777;
    font-size:18px;
    margin-top:-10px;
    margin-bottom:20px;
}

/* 편지지 */
.letter-paper {
    background: #fffdf7;
    border-radius: 25px;
    padding: 50px;
    margin-top: 30px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.1);
    border: 2px solid #f3e7d3;
    line-height: 2;
    font-size: 22px;
    color: #555;
    white-space: pre-wrap;
    font-family: Georgia, serif;
}

/* 편지 제목 */
.letter-title {
    text-align: center;
    font-size: 34px;
    font-weight: bold;
    margin-bottom: 35px;
    color: #c97b84;
}

/* 결과 박스 */
.result-box {
    background: white;
    border-radius: 25px;
    padding: 35px;
    margin-top: 30px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

/* 선물 버튼 */
.big-gift-button {
    margin-top: 45px;
    margin-bottom: 25px;
}

/* 선물 섹션 */
.gift-section {
    background: white;
    border-radius: 30px;
    padding: 45px;
    margin-top: 30px;
    text-align:center;
    box-shadow: 0 6px 20px rgba(0,0,0,0.08);
}

/* 선물 아이템 */
.gift-items {
    display:flex;
    justify-content:center;
    gap:40px;
    flex-wrap:wrap;
    margin-top:35px;
    margin-bottom:35px;
}

.gift-card {
    background:#fffaf5;
    border-radius:25px;
    padding:30px;
    width:240px;
    box-shadow:0 4px 12px rgba(0,0,0,0.06);
}

.gift-emoji {
    font-size:80px;
    margin-bottom:15px;
}

.gift-title {
    font-size:24px;
    font-weight:bold;
    color:#555;
    margin-bottom:10px;
}

.gift-desc {
    color:#777;
    line-height:1.7;
    font-size:17px;
}

.final-message {
    margin-top:35px;
    font-size:24px;
    font-weight:700;
    color:#c97b84;
    line-height:1.8;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# 타이핑 효과
# -----------------------------------
def typewriter(text, speed=0.01):

    placeholder = st.empty()
    typed = ""

    for char in text:

        typed += char

        html = f"""
<div class="bubble">
{typed}
</div>
"""

        placeholder.markdown(html, unsafe_allow_html=True)

        time.sleep(speed)

# -----------------------------------
# 질문 리스트
# -----------------------------------
questions = [
    "Q. 솔직히 키울 때 더 고생했던 아이는?",
    "Q. 어릴 때 더 많이 안아줬던 것 같은 아이는?",
    "Q. 자라면서 더 많이 안아주고 손을 잡았던 것 같은 아이는?",
    "Q. 학창시절 하는 짓이 더 예뻤던 아이는?",
    "Q. 어릴 때 더 자주 웃었던 아이는?",
    "Q. 한 명이랑만 갈 수 있다면 같이 여행가고 싶은 아이는?",
    "Q. 먼저 연애를 시작할 것 같은 아이는?",
    "Q. 어떤 사위 데려올 지 더 걱정되는 아이는?",
    "Q. 알아서 혼자 잘 살 것 같은 아이는?",
    "Q. 나이 들어서 나한테 더 연락 자주하거나 찾아올 것 같은 아이는?",
    "Q. 요즘 더 보고 싶은 아이는?"
]

last_question = "Q. 지금 가장 보고 싶은 아이는?"

question_emojis = [
    "👶",
    "🤗",
    "💖",
    "🎒",
    "😆",
    "✈️",
    "💕",
    "😮",
    "💪",
    "📞",
    "🥺",
    "❤️"
]

small_messages = [
    "😊 추억을 떠올려보세요!",
    "💖 정말 솔직하게 답해주세요!",
    "👀 꽤 중요한 질문이에요!",
    "🎁 거의 다 왔어요!",
    "💕 신중하게 생각해주세요~",
    "🥰 소중한 기억들이죠?"
]

# -----------------------------------
# 답변 처리
# -----------------------------------
def answer_question(answer):

    with st.spinner("다음 질문으로 이동 중... 💭"):
        time.sleep(0.35)

    st.session_state.answers.append(answer)
    st.session_state.question_index += 1

# -----------------------------------
# 첫 화면
# -----------------------------------
if st.session_state.page == "intro":

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
<div class="bubble">
놀라셨죠? <br>
이번 어버이날엔 소정이가 작은 이벤트를 준비해보았어요!
</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="gift">
🎁
</div>
""", unsafe_allow_html=True)

    if st.button("선물 상자 열기"):
        st.session_state.page = "guide"
        st.rerun()

# -----------------------------------
# 안내 화면
# -----------------------------------
elif st.session_state.page == "guide":

    if not st.session_state.typed_guide:

        typewriter(
            "아! 선물을 받기 전에 몇 가지 질문에 답해주셔야 해요! "
            "신중하게 답해주셔야 합니다~?"
        )

        st.session_state.typed_guide = True

    else:

        st.markdown("""
<div class="bubble">
아! 선물을 받기 전에 몇 가지 질문에 답해주셔야 해요!<br>
신중하게 답해주셔야 합니다~?
</div>
""", unsafe_allow_html=True)

    if st.button("START 💌"):
        st.session_state.page = "questions"
        st.rerun()

# -----------------------------------
# 질문 화면
# -----------------------------------
elif st.session_state.page == "questions":

    idx = st.session_state.question_index

    total_questions = len(questions) + 1
    progress = min(idx / total_questions, 1.0)

    st.progress(progress)

    st.markdown(f"""
<div class="progress-text">
{min(idx + 1, total_questions)} / {total_questions}
</div>
""", unsafe_allow_html=True)

    if idx <= len(questions):

        st.markdown("""
<div class="mini-tag">
💌 소정이가 묻습니다!
</div>
""", unsafe_allow_html=True)

        st.markdown(f"""
<div class="small-message">
{small_messages[idx % len(small_messages)]}
</div>
""", unsafe_allow_html=True)

    # 일반 질문
    if idx < len(questions):

        question_html = f"""
<div class="question-box">

<h1 style="text-align:center;">
{question_emojis[idx]}
</h1>

<h2 style="text-align:center; line-height:1.6;">
{questions[idx]}
</h2>

</div>
"""

        st.markdown(question_html, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.button(
                "지은",
                key=f"jieun_{idx}",
                on_click=answer_question,
                args=("지은",)
            )

        with col2:
            st.button(
                "소정",
                key=f"sojung_{idx}",
                on_click=answer_question,
                args=("소정",)
            )

    # 마지막 질문
    elif idx == len(questions):

        last_html = f"""
<div class="question-box">

<h1 style="text-align:center;">
{question_emojis[-1]}
</h1>

<h2 style="text-align:center; line-height:1.6;">
{last_question}
</h2>

</div>
"""

        st.markdown(last_html, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.button(
                "지은",
                key="last_jieun",
                on_click=answer_question,
                args=("지은",)
            )

        with col2:
            st.button(
                "소정",
                key="last_sojung",
                on_click=answer_question,
                args=("소정",)
            )

        with col3:
            st.button(
                "둘 다",
                key="last_both",
                on_click=answer_question,
                args=("둘다",)
            )

    # 마지막 화면
    else:

        if not st.session_state.typed_final:

            typewriter(
                "잠시만요... 정말 신중하게 대답하셨나요?\n\n"
                "그렇다면 마지막으로 드릴 말씀이 있습니다 💌"
            )

            st.session_state.typed_final = True

        else:

            st.markdown("""
<div class="bubble">
잠시만요... 정말 신중하게 대답하셨나요?<br><br>
그렇다면 마지막으로 드릴 말씀이 있습니다 💌
</div>
""", unsafe_allow_html=True)

        # 편지 버튼
        if not st.session_state.show_letter:

            if st.button("💌 편지 읽기"):
                st.session_state.show_letter = True
                st.rerun()

        # 편지 출력
        else:

            jieun_count = st.session_state.answers.count("지은")
            sojung_count = st.session_state.answers.count("소정")

            letter = """
부모님께

벌써 2026년 5월 8일, 어버이날이 왔네요!

올해는 직접 축하해드릴 수 있을 줄 알았는데,
또 이렇게 먼 곳에서나마 작은 인사를 드리게 되었네요 :)

그래도 올해는 조금 특별하게 해보고 싶어서,
제가 할 수 있는 가장 창의적인 방법으로 준비해보았습니다!!

앞에 질문들은 재밌게 잘 풀어보셨나요~?
'지금 가장 보고 싶은 아이'로는
당연히 소정이 뽑으셨겠죠~?? 😆

가정의 달이 되니 괜스레 부모님 생각도 자주 나고,
최근에는 전화도 더 자주 드렸던 것 같아요ㅎㅎ

취업 준비를 하고,
언니도 직장인이 되어가는 모습을 보면서
진짜 저희가 어른이 되어가고 있다는 걸 느껴요.

그와 동시에
부모님이 얼마나 대단하고 소중한 존재인지
하루하루 더 많이 깨닫고 있어요.

앞으로는 저희가 더 잘할게요!! 💖

항상 감사하고,
늘 사랑합니다 ♡♥♡♥
"""

            # 편지 타이핑
            if not st.session_state.letter_typed:

                placeholder = st.empty()
                typed = ""

                for char in letter:

                    typed += char

                    letter_html = f"""
<div class="letter-paper">

<div class="letter-title">
💌 부모님께
</div>

{typed}

</div>
"""

                    placeholder.markdown(
                        letter_html,
                        unsafe_allow_html=True
                    )

                    time.sleep(0.01)

                st.session_state.letter_typed = True

                st.balloons()

            else:

                final_letter = f"""
<div class="letter-paper">

<div class="letter-title">
💌 부모님께
</div>

{letter}

</div>
"""

                st.markdown(final_letter, unsafe_allow_html=True)

            # 결과 집계
            st.markdown(f"""
<div class="result-box">

<h2>📊 오늘의 결과</h2>

<h1 style="margin-top:25px;">
💖 소정 {sojung_count} : {jieun_count} 지은 💖
</h1>

<p style="margin-top:20px; color:#666; font-size:18px;">
부모님의 선택 하나하나가 너무 재밌었어요 😆
</p>

</div>
""", unsafe_allow_html=True)

        
            # 마지막 선물 버튼
            # -----------------------------------
            st.markdown("<div class='big-gift-button'>", unsafe_allow_html=True)

            if st.button("🎁 마지막 선물 열기 🎁"):
                st.session_state.show_gift = True
                st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

            # -----------------------------------
            # 선물 공개
            # -----------------------------------
            if st.session_state.show_gift:

                st.markdown("""
<div class="gift-section">

<h1 style="font-size:42px;">
🎉 짜잔~!! 🎉
</h1>

<p style="font-size:22px; color:#666; margin-top:15px;">
올해 어버이날 선물입니다 💖
</p>

<div class="gift-items">

<div class="gift-card">

<div class="gift-emoji">
💵🍎
</div>

<div class="gift-title">
현금 사과박스
</div>

<div class="gift-desc">
5만원권이 가득 담긴<br>
사랑의 사과박스!!
</div>

</div>

<div class="gift-card">

<div class="gift-emoji">
🎁🌿
</div>

<div class="gift-title">
공진단 & 인삼세트
</div>

<div class="gift-desc">
부모님 건강 챙기기 프로젝트 💪
</div>

</div>

</div>

<div class="final-message">
올해는 2D로만 준비를 했는데,<br>
내년에는 꼭 4D로다가 준비해드릴게요!! 💖
</div>

</div>
""", unsafe_allow_html=True)

                st.balloons()