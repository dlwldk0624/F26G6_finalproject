import streamlit as st
from utils.supabase_client import (
    save_grammar_note,
    load_grammar_note,
    save_grammar_score,
    load_grammar_scores,
)

LESSON_ID = "Lesson 5"

# ---------------------------------------------------------
# 0. 상태 초기화 & 전체 화면 모드 설정
# ---------------------------------------------------------
if "grammar_fullscreen" not in st.session_state:
    st.session_state["grammar_fullscreen"] = False

if "quiz_submitted" not in st.session_state:
    st.session_state["quiz_submitted"] = False

if "quiz_attempt" not in st.session_state:
    st.session_state["quiz_attempt"] = 1

# 상단 타이틀 및 전체 화면 모드 전환 버튼
header_col1, header_col2 = st.columns([4, 1.3])
with header_col1:
    st.title("🧩 Grammar: 언어 형식 익히기")
    st.caption("Lesson 5 · Happy Birthday Around the World | 핵심 문법: When / Why ~ Because / 날짜와 서수")

with header_col2:
    st.write("")
    btn_label = "🗗 기본 화면으로 돌아가기" if st.session_state["grammar_fullscreen"] else "🖥️ 학습 영역 전체 화면"
    if st.button(btn_label, use_container_width=True, type="secondary"):
        st.session_state["grammar_fullscreen"] = not st.session_state["grammar_fullscreen"]
        st.rerun()

# 전체 화면 모드 활성화 시 사이드바와 상단 툴바를 숨기고 콘텐츠 영역 확장
if st.session_state["grammar_fullscreen"]:
    st.markdown(
        """
        <style>
            [data-testid="stSidebar"] { display: none !important; }
            [data-testid="stSidebarCollapsedControl"] { display: none !important; }
            header[data-testid="stHeader"] { visibility: hidden; height: 0px; }
            .block-container {
                max-width: 1200px !important;
                padding-top: 1.5rem !important;
                padding-left: 2rem !important;
                padding-right: 2rem !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.info("🖥️ **전체 화면 집중 모드**가 켜져 있습니다. 우측 상단 버튼으로 사이드바를 다시 열 수 있습니다.")

user = st.session_state.get("user")

# 4단계 학습 순서 탭
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1️⃣ 예문 관찰 & 규칙 발견",
        "2️⃣ 짧은 문법 설명 영상",
        "3️⃣ 나만의 규칙 & 예문 노트",
        "4️⃣ 형성평가 미니 테스트",
    ]
)

# =========================================================
# 1단계: 학생이 먼저 예문을 보고 문법 패턴 관찰 (귀납적 학습)
# =========================================================
with tab1:
    st.subheader("🔍 1단계: 예문을 관찰하고 숨은 규칙을 찾아보세요!")
    st.markdown("문법 설명을 보기 전에, 아래 예문에서 **색깔로 표시된 부분**에 집중하며 어떤 공통점과 규칙이 있는지 추측해 보세요.")

    col_obs1, col_obs2 = st.columns(2)

    with col_obs1:
        with st.container(border=True):
            st.markdown("#### 📌 관찰 카드 A: 묻고 답하기 (`When` / `Why`)")
            st.markdown(
                """
                * **A:** :blue[**When**] is your birthday?  
                  **B:** It’s on July 15th.
                * **A:** :blue[**When**] is the school festival?  
                  **B:** It’s on October 24th.
                * **A:** :orange[**Why**] do you eat seaweed soup?  
                  **B:** :green[**Because**] it reminds us of our moms.
                * **A:** :orange[**Why**] do you eat long noodles?  
                  **B:** :green[**Because**] we wish for a long life.
                """
            )
            st.divider()
            q_a1 = st.radio(
                "질문 1) 시간이나 날짜(때)를 물어볼 때 문장 맨 앞에 어떤 단어를 썼나요?",
                ["선택해 보세요", "Why", "When", "Where"],
                key="obs_q1",
            )
            if q_a1 == "When":
                st.success("정답! 때(날짜, 시간)를 물을 때는 **When**을 문장 맨 앞에 씁니다.")
            elif q_a1 != "선택해 보세요":
                st.warning("대답이 '7월 15일', '10월 24일'처럼 날짜인 질문의 맨 앞 단어를 다시 살펴보세요!")

            q_a2 = st.radio(
                "질문 2) 'Why ~?'로 이유를 물었을 때, 대답은 주로 어떤 단어로 시작하나요?",
                ["선택해 보세요", "It's on ~", "Because ~", "Happy ~"],
                key="obs_q2",
            )
            if q_a2 == "Because ~":
                st.success("정확해요! **Why**로 이유를 물으면 **Because + 주어 + 동사**로 이유를 답합니다.")
            elif q_a2 != "선택해 보세요":
                st.warning("초록색으로 표시된 대답의 첫 단어를 확인해 보세요!")

    with col_obs2:
        with st.container(border=True):
            st.markdown("#### 📌 관찰 카드 B: 날짜와 숫자 표현 (`on` + 달 + 서수)")
            st.markdown(
                """
                * My birthday is :violet[**on**] May :red[**3rd**]. *(5월 3일)*
                * It’s :violet[**on**] March :red[**2nd**]. *(3월 2일)*
                * Tomorrow is July :red[**15th**]. *(7월 15일)*
                * Hangul Day is :violet[**on**] October :red[**9th**]. *(10월 9일)*
                * Christmas Eve is :violet[**on**] December :red[**24th**]. *(12월 24일)*
                * Today is January :red[**1st**]. *(1월 1일)*
                """
            )
            st.divider()
            q_b1 = st.radio(
                "질문 3) 구체적인 날짜(달 + 일) 앞에는 주로 어떤 전치사를 붙였나요?",
                ["선택해 보세요", "in", "at", "on"],
                key="obs_q3",
            )
            if q_b1 == "on":
                st.success("맞아요! 구체적인 날짜(달 + 일) 앞에는 전치사 **on**을 씁니다.")
            elif q_b1 != "선택해 보세요":
                st.warning("보라색으로 표시된 두 글자 단어를 찾아보세요!")

            q_b2 = st.radio(
                "질문 4) 날짜의 '일'을 쓸 때 숫자 뒤에 붙는 모양으로 알맞은 관찰은?",
                [
                    "선택해 보세요",
                    "모든 숫자 뒤에 무조건 -th만 붙는다.",
                    "1은 -st, 2는 -nd, 3은 -rd가 붙고(11·12·13 제외), 나머지 대부분은 -th가 붙는다.",
                    "숫자 앞에 the만 붙이고 뒤에는 아무것도 안 붙인다.",
                ],
                key="obs_q4",
            )
            if q_b2.startswith("1은 -st"):
                st.success("완벽한 관찰입니다! 날짜를 나타낼 때는 순서를 표현하는 **서수**(1st, 2nd, 3rd, 15th, 24th 등)를 사용합니다.")
            elif q_b2 != "선택해 보세요":
                st.warning("1st, 2nd, 3rd와 9th, 15th, 24th의 끝부분이 어떻게 다른지 비교해 보세요!")

    with st.expander("💡 내가 발견한 규칙 최종 확인하기 (질문 4개를 모두 살펴본 뒤 열어보세요)"):
        st.markdown(
            """
            1. **When 의문문**: 때(날짜·시간)를 물을 때 문장 맨 앞에 `When`을 씁니다. (`When is your birthday?`, `When do you ~?`)
            2. **Why ~? / Because ~.**: 이유를 물을 때 `Why ~?`로 묻고, `Because + 주어 + 동사 ~.`로 이유를 답합니다.
            3. **날짜와 서수 표현**: 구체적인 날짜는 **`on + 달 + 서수`** 형태로 말하거나 씁니다.
               - 끝자리가 1, 2, 3인 서수(단, 11, 12, 13 제외): `1st (first)`, `2nd (second)`, `3rd (third)`, `21st (twenty-first)`, `22nd (twenty-second)`
               - 그 외 대부분의 서수: 숫자 뒤에 `-th` (`4th`, `9th`, `15th`, `24th`)
            """
        )

# =========================================================
# 2단계: 짧은 문법 설명 영상 및 핵심 정리 확인
# =========================================================
with tab2:
    st.subheader("🎬 2단계: 짧은 문법 설명 영상으로 확인하기")
    st.markdown("1단계에서 스스로 발견한 규칙이 맞는지 짧은 강의 영상과 요약표로 확인해 봅시다.")

    vid_col, note_col = st.columns([1.4, 1])

    with vid_col:
        st.video("https://www.youtube.com/watch?v=t0Q2otsqC4I")
        st.caption("※ 위 영상은 샘플 임베드입니다. `pages/grammar.py`의 `st.video(...)` URL을 선생님의 실제 문법 설명 영상 링크로 교체해 사용하세요.")

    with note_col:
        with st.container(border=True):
            st.markdown("#### 📋 핵심 문법 한눈에 보기")
            st.markdown(
                """
                **① 의문사 `When` & `Why`**
                - **When** is your birthday? *(언제~?)*  
                  → It’s **on July 15th**.
                - **Why** do you eat seaweed soup? *(왜~?)*  
                  → **Because** it reminds us of our moms.

                **② 날짜와 서수 (Ordinal Numbers)**
                - 구체적인 날짜 형식: **`on` + 월 + 서수** *(월만 단독으로 쓸 때는 `in`)*
                - 주의해야 할 서수 철자:
                  - `1st` (first), `2nd` (second), `3rd` (third)
                  - `5th` (**fifth**), `8th` (**eighth**), `9th` (**ninth**)
                  - `12th` (**twelfth**), `20th` (**twentieth**)
                  - `24th` (twenty-**fourth**)
                """
            )

# =========================================================
# 3단계: 학생이 이해한 문법 규칙 직접 정리 & 나만의 예문 작성 (+ Supabase 저장)
# =========================================================
with tab3:
    st.subheader("✍️ 3단계: 내가 이해한 규칙 정리 & 나만의 예문 만들기")
    st.markdown("배운 내용을 내 말로 정리하고, 내 생일이나 좋아하는 날을 넣어 직접 영어 문장을 만들어 보세요.")

    saved_rule = ""
    saved_examples = ""
    if user:
        existing_note = load_grammar_note(user["id"], LESSON_ID)
        if existing_note:
            saved_rule = existing_note.get("rule_summary", "")
            saved_examples = existing_note.get("custom_examples", "")
    else:
        saved_rule = st.session_state.get("local_rule_summary", "")
        saved_examples = st.session_state.get("local_custom_examples", "")

    with st.form("student_grammar_note_form"):
        rule_input = st.text_area(
            "1. 내가 이해한 문법 규칙을 한두 줄로 정리해 보세요:",
            value=saved_rule,
            height=110,
            placeholder="예) 날짜를 물어볼 때는 When을 쓰고, 구체적인 날짜 앞에는 on + 달 + 서수(1st, 2nd, 3rd, 24th 등)를 쓴다. 이유를 물을 땐 Why, 대답은 Because로 시작한다!",
        )

        st.markdown("**2. 나만의 예문 작성하기** (아래 힌트를 참고해 2~3문장을 직접 써보세요)")
        st.caption("힌트: `When is ~? / It's on ~.` 또는 `Why do you ~? / Because ~.` 패턴 활용")

        example_input = st.text_area(
            "나의 영어 예문:",
            value=saved_examples,
            height=140,
            placeholder="예)\nA: When is your birthday?\nB: It's on November 24th.\nA: Why do you like winter?\nB: Because I can make a snowman.",
        )

        submitted_note = st.form_submit_button("💾 내 문법 노트 저장하기", type="primary")

        if submitted_note:
            if not rule_input.strip() and not example_input.strip():
                st.warning("저장할 규칙 정리나 예문을 먼저 입력해 주세요.")
            else:
                if user:
                    ok, msg = save_grammar_note(user["id"], LESSON_ID, rule_input, example_input)
                    if ok:
                        st.success(msg)
                    else:
                        st.error(msg)
                else:
                    st.session_state["local_rule_summary"] = rule_input
                    st.session_state["local_custom_examples"] = example_input
                    st.info("현재 **비로그인 상태**이므로 브라우저 임시 세션에만 저장되었습니다. 왼쪽 사이드바에서 로그인하면 **Supabase**에 영구 저장됩니다!")

# =========================================================
# 4단계: 짧은 테스트 (즉시 피드백 + 점수 표시 + 재도전 + Supabase 점수 저장)
# =========================================================
with tab4:
    st.subheader("📝 4단계: Grammar 미니 테스트 (총 5문항)")
    st.markdown("문제를 선택하면 **즉시 정답 여부와 해설**을 확인할 수 있습니다. 모든 문제를 푼 뒤 점수를 확인하고 저장해 보세요!")

    QUIZ_DATA = [
        {
            "id": "q1",
            "question": "1. 다음 대화의 빈칸에 가장 알맞은 말은?\n\n**A:** _________ is your sister's birthday?  \n**B:** It’s on April 2nd.",
            "options": ["Why", "When", "Where", "What"],
            "answer": "When",
            "explanation": "대답이 '4월 2일(It's on April 2nd)'이라는 날짜(때)이므로 의문사 **When**이 알맞습니다.",
        },
        {
            "id": "q2",
            "question": "2. 다음 대화의 빈칸 (A)와 (B)에 들어갈 말이 바르게 짝지어진 것은?\n\n**A:** **(A)** do you eat cake on your birthday?  \n**B:** **(B)** it is sweet and delicious!",
            "options": [
                "(A) When - (B) Because",
                "(A) Why - (B) So",
                "(A) Why - (B) Because",
                "(A) What - (B) Because",
            ],
            "answer": "(A) Why - (B) Because",
            "explanation": "이유를 물을 때는 **Why**를 쓰고, 그 이유를 답할 때는 **Because**로 시작합니다.",
        },
        {
            "id": "q3",
            "question": "3. '나의 생일은 8월 3일이다.'를 영어로 바르게 옮긴 것은?",
            "options": [
                "My birthday is in August 3.",
                "My birthday is on August 3th.",
                "My birthday is on August 3rd.",
                "My birthday is at August 3nd.",
            ],
            "answer": "My birthday is on August 3rd.",
            "explanation": "구체적인 날짜 앞에는 전치사 **on**을 쓰고, 3의 서수는 third이므로 **3rd**로 표기합니다.",
        },
        {
            "id": "q4",
            "question": "4. 다음 중 숫자와 서수의 줄임 표현이 **잘못** 연결된 것은?",
            "options": [
                "1 - 1st",
                "2 - 2nd",
                "12 - 12nd",
                "24 - 24th",
            ],
            "answer": "12 - 12nd",
            "explanation": "12의 서수는 twelfth이므로 **12th**로 써야 합니다. 끝자리가 2인 서수는 2nd, 22nd, 32nd처럼 -nd를 쓰지만, 11·12·13은 예외적으로 -th를 붙입니다.",
        },
        {
            "id": "q5",
            "question": "5. 다음 빈칸에 들어갈 말로 알맞은 것은?\n\nChristmas is _________ December _________.",
            "options": [
                "in - 25th",
                "on - 25th",
                "on - 25rd",
                "at - 25st",
            ],
            "answer": "on - 25th",
            "explanation": "구체적인 날짜 앞에는 **on**을 쓰고, 25의 서수(twenty-fifth)는 **25th**입니다.",
        },
    ]

    attempt = st.session_state["quiz_attempt"]
    correct_count = 0
    answered_count = 0

    for item in QUIZ_DATA:
        with st.container(border=True):
            st.markdown(item["question"])
            choice = st.radio(
                "정답 선택:",
                item["options"],
                index=None,
                key=f"{item['id']}_attempt_{attempt}",
                label_visibility="collapsed",
            )

            if choice is not None:
                answered_count += 1
                if choice == item["answer"]:
                    correct_count += 1
                    st.success(f"⭕ 정답입니다! — {item['explanation']}")
                else:
                    st.error(f"❌ 오답입니다. (정답: **{item['answer']}**) — {item['explanation']}")

    st.divider()

    score_col1, score_col2 = st.columns([2, 1])
    total_q = len(QUIZ_DATA)
    score_100 = int((correct_count / total_q) * 100)

    with score_col1:
        st.metric(
            label=f"현재 진행 및 점수 ({answered_count}/{total_q} 문항 응답 완료)",
            value=f"{score_100}점 ({correct_count} / {total_q} 정답)",
        )

    with score_col2:
        st.write("")
        if st.button("🔄 테스트 다시 풀기 (재도전)", use_container_width=True):
            st.session_state["quiz_attempt"] += 1
            st.session_state.pop("score_saved_for_attempt", None)
            st.rerun()

    if answered_count == total_q:
        if score_100 == 100:
            st.balloons()
            st.success("🎉 만점입니다! Lesson 5 핵심 문법을 완벽하게 마스터했어요!")
        elif score_100 >= 60:
            st.info("👍 잘했어요! 틀린 문항의 해설을 한 번 더 확인해 보세요.")
        else:
            st.warning("💪 1단계 예문과 2단계 영상을 다시 복습한 뒤 재도전해 보세요!")

        if user:
            already_saved = st.session_state.get("score_saved_for_attempt") == attempt
            if st.button(
                "✅ 저장 완료" if already_saved else "☁️ 내 점수 Supabase에 저장하기",
                type="primary",
                disabled=already_saved,
            ):
                ok, msg = save_grammar_score(user["id"], LESSON_ID, score_100, 100)
                if ok:
                    st.session_state["score_saved_for_attempt"] = attempt
                    st.success(msg)
                else:
                    st.error(msg)
        else:
            st.caption("💡 왼쪽 사이드바에서 로그인하면 테스트 점수를 Supabase에 기록하고 누적 성적을 확인할 수 있습니다.")

    if user:
        history = load_grammar_scores(user["id"], LESSON_ID)
        if history:
            with st.expander("📊 나의 최근 테스트 점수 기록 (Supabase)"):
                for idx, rec in enumerate(history, start=1):
                    date_str = rec["created_at"][:10]
                    st.write(f"{idx}. **{rec['score']}점** / {rec['total']}점 *(응시일: {date_str})*")
