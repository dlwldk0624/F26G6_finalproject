import logging
from collections import defaultdict

import pandas as pd
import streamlit as st

LESSON_ID = "Lesson 5"
logger = logging.getLogger(__name__)

REVIEW_ITEMS = [('g1',
  'Choose the best question word.\n\nA: ______ is the school concert?  \nB: It’s on June 18th.',
  ['Why', 'When', 'Where', 'What'],
  'When',
  'When asks about a time or date.'),
 ('g2',
  'Complete the dialogue.\n'
  '\n'
  'A: Why do you like birthday parties?  \n'
  'B: ______ I can spend time with my friends.',
  ['When', 'Where', 'Because', 'What'],
  'Because',
  'Because introduces a reason.'),
 ('g3',
  'Which sentence is grammatically correct?',
  ['The party is on October 21th.',
   'The party is in October 21st.',
   'The party is at October 21nd.',
   'The party is on October 21st.'],
  'The party is on October 21st.',
  'Use on for an event on a specific date. The ordinal form of 21 is 21st.'),
 ('g4',
  'What is the correct ordinal form of 12?',
  ['12nd', '12th', '12rd', '12st'],
  '12th',
  'The ordinal form of 12 is twelfth (12th).'),
 ('g5',
  'Choose the correct preposition.\n\nOur class party is ______ September 8th.',
  ['in', 'at', 'from', 'on'],
  'on',
  'Use on when saying that an event happens on a specific date.'),
 ('r1',
  'Which sentence best summarizes the story?',
  ['Hajun learns how to prepare food for a camp dinner.',
   'Hajun enjoys a birthday celebration with traditions from five countries.',
   'Hajun and his friends travel to five countries.'],
  'Hajun enjoys a birthday celebration with traditions from five countries.',
  'The whole story describes birthday traditions shared by Hajun’s friends.'),
 ('r2',
  'Who brings the long noodles at lunch?',
  ['Lena', 'Diego', 'Mei'],
  'Mei',
  'Paragraph 4: At lunch, Mei brings a big bowl of long noodles.'),
 ('r3',
  'What does Lucas do in the evening?',
  ['He pulls Hajun’s ear.', 'He hangs a piñata.', 'He brings seaweed soup.'],
  'He pulls Hajun’s ear.',
  'Paragraph 5: Lucas gently pulls Hajun’s ear.'),
 ('r4',
  'Why does seaweed soup remind Hajun of his mom?',
  ['Because his mom makes long noodles.',
   'Because his mom works at the camp.',
   'Because mothers eat it after they have a baby.'],
  'Because mothers eat it after they have a baby.',
  'Paragraph 3 explains the connection between seaweed soup and mothers.'),
 ('r5',
  'Why does Lena finally say ‘Happy birthday’ to Hajun?',
  ['Because it is now his birthday.',
   'Because she thinks early greetings bring good luck.',
   'Because Hajun is leaving the camp.'],
  'Because it is now his birthday.',
  'Paragraph 2 explains why Lena wants to wait. In paragraph 6, it is already Hajun’s birthday.')]


def verified_teacher_client():
    user = st.session_state.get("user")
    client = st.session_state.get("supabase_client")
    if not isinstance(user, dict) or not user.get("id") or client is None:
        return None
    uid = str(user["id"])
    try:
        session = client.auth.get_session()
        if not session or not session.user or str(session.user.id) != uid:
            return None
        rows = client.table("teacher_accounts").select("user_id").eq("user_id", uid).limit(1).execute().data
        return client if rows and str(rows[0]["user_id"]) == uid else None
    except Exception as exc:
        logger.warning("Teacher authorization unavailable (%s)", type(exc).__name__)
        return None


def fetch_rows(client, table, fields, keys, filters=None):
    output = []
    offset = 0
    while True:
        query = client.table(table).select(fields)
        for key, value in (filters or {}).items():
            query = query.eq(key, value)
        for key in keys:
            query = query.order(key)
        rows = query.range(offset, offset + 199).execute().data or []
        if not rows:
            return output
        output.extend(rows)
        offset += len(rows)


def load_class_data(client):
    teacher_ids = {str(r["user_id"]) for r in fetch_rows(client, "teacher_accounts", "user_id", ["user_id"])}
    directory = fetch_rows(client, "student_usernames", "user_id,username", ["user_id"])
    students = {str(r["user_id"]): r["username"] for r in directory if str(r["user_id"]) not in teacher_ids}
    notes = fetch_rows(client, "grammar_notes", "user_id,rule_summary,custom_examples,created_at", ["user_id"], {"lesson_id": LESSON_ID})
    reading = fetch_rows(client, "reading_scores", "user_id,attempt_id,score,total,percentage,completed_at,answers", ["completed_at", "attempt_id"], {"lesson_id": LESSON_ID, "activity_id": "reading-check"})
    challenge = fetch_rows(client, "challenge_results", "user_id,attempt_id,grammar_score,reading_score,total_score,total_questions,answers,submitted_at,attempt", ["submitted_at", "attempt_id"], {"lesson_id": LESSON_ID})
    return students, {str(r["user_id"]): r for r in notes if str(r["user_id"]) in students}, group_attempts(reading, students, "completed_at"), group_attempts(challenge, students, "submitted_at")


def group_attempts(rows, students, date_key):
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        uid = str(row["user_id"])
        attempt_id = str(row["attempt_id"])
        if uid in students and attempt_id not in seen:
            groups[uid].append(row)
            seen.add(attempt_id)
    for records in groups.values():
        records.sort(key=lambda r: (pd.to_datetime(r[date_key], utc=True), str(r["attempt_id"])), reverse=True)
    return groups


def has_note(row):
    return bool(row and (str(row.get("rule_summary") or "").strip() or str(row.get("custom_examples") or "").strip()))


def score_percent(row, score_key, total_key):
    if not row or not row.get(total_key):
        return None
    return round(100 * row[score_key] / row[total_key], 1)


def build_overview(students, notes, reading, challenge):
    rows = []
    for uid, name in sorted(students.items(), key=lambda p: p[1].casefold()):
        r, c = reading.get(uid, []), challenge.get(uid, [])
        last_r, last_c = (r[0] if r else None), (c[0] if c else None)
        rows.append({
            "Student ID": name,
            "Grammar notes": "Submitted" if has_note(notes.get(uid)) else "Not submitted",
            "Reading attempts": len(r),
            "Latest Reading (%)": score_percent(last_r, "score", "total"),
            "Challenge attempts": len(c),
            "Latest Grammar (/5)": last_c["grammar_score"] if last_c else None,
            "Latest Reading (/5)": last_c["reading_score"] if last_c else None,
            "Latest Challenge (%)": score_percent(last_c, "total_score", "total_questions"),
            "Best Challenge (%)": max((score_percent(a, "total_score", "total_questions") for a in c), default=None),
            "Status": "Challenge completed" if c else ("In progress" if r or has_note(notes.get(uid)) else "No saved activity"),
        })
    return pd.DataFrame(rows)


def average_label(values):
    valid = [float(v) for v in values if v is not None and pd.notna(v)]
    return f"{sum(valid) / len(valid):.1f}%" if valid else "—"


def item_analysis(challenge):
    latest = [records[0] for records in challenge.values() if records]
    rows = []
    for qid, question, options, correct, explanation in REVIEW_ITEMS:
        answers = [r["answers"][qid] for r in latest if isinstance(r.get("answers"), dict) and r["answers"].get(qid) in options]
        n = len(answers)
        n_correct = sum(a == correct for a in answers)
        rows.append({"Question": qid.upper(), "Area": "Grammar" if qid.startswith("g") else "Reading", "Correct (%)": round(n_correct / n * 100, 1) if n else None, "Correct": n_correct, "Responses": n, "Question text": question, "Correct answer": correct})
    return pd.DataFrame(rows)


def local_date(value):
    if not value:
        return "—"
    try:
        return pd.to_datetime(value, utc=True).tz_convert("Asia/Seoul").strftime("%Y-%m-%d %H:%M")
    except (ValueError, TypeError):
        return "—"


def render_individual(students, notes, reading, challenge):
    uid = st.selectbox("Select a Student ID", sorted(students, key=lambda u: students[u].casefold()), format_func=lambda u: students[u], key="teacher_selected_student")
    r, c = reading.get(uid, []), challenge.get(uid, [])
    note = notes.get(uid)
    cols = st.columns(3)
    cols[0].metric("Reading attempts", len(r))
    cols[1].metric("Challenge attempts", len(c))
    cols[2].metric("Latest Challenge", f"{c[0]['total_score']} / {c[0]['total_questions']}" if c else "—")
    st.subheader("📝 Grammar Notes")
    if has_note(note):
        with st.container(border=True):
            st.markdown("**My Grammar Rules**")
            st.text(note.get("rule_summary") or "No rules written.")
            st.markdown("**My Example Sentences**")
            st.text(note.get("custom_examples") or "No examples written.")
    else:
        st.info("This student has not saved any grammar notes yet.")
    st.subheader("📖 Reading Check History")
    if r:
        st.dataframe(pd.DataFrame([{"Completed (KST)": local_date(a["completed_at"]), "Score": f"{a['score']} / {a['total']}", "Percentage": a["percentage"]} for a in r]), hide_index=True, use_container_width=True)
    else:
        st.caption("No saved Reading Check attempts.")
    st.subheader("🏆 Final Challenge History")
    if not c:
        st.caption("No saved Final Challenge attempts.")
        return
    st.dataframe(pd.DataFrame([{"Submitted (KST)": local_date(a["submitted_at"]), "Grammar (/5)": a["grammar_score"], "Reading (/5)": a["reading_score"], "Total (/10)": a["total_score"]} for a in c]), hide_index=True, use_container_width=True)
    progress = pd.DataFrame([{"Submission": i + 1, "Total (%)": score_percent(a, "total_score", "total_questions")} for i, a in enumerate(reversed(c))]).set_index("Submission")
    st.line_chart(progress)
    selected = st.selectbox("Review a submitted attempt", list(range(len(c))), format_func=lambda i: f"{local_date(c[i]['submitted_at'])} · {c[i]['total_score']}/{c[i]['total_questions']}", key=f"teacher_review_{uid}")
    answers = c[selected].get("answers") or {}
    if isinstance(answers, dict):
        for qid, question, options, correct, explanation in REVIEW_ITEMS:
            chosen = answers.get(qid)
            with st.expander(f"{qid.upper()} · {'Correct' if chosen == correct else 'Incorrect' if chosen in options else 'Unavailable'}"):
                st.write(question)
                st.text(f"Student answer: {chosen if chosen in options else 'Unavailable'}")
                st.text(f"Correct answer: {correct}")
                st.write(explanation)


def render_teacher_dashboard():
    client = verified_teacher_client()
    if client is None:
        st.error("Teacher access is restricted to approved accounts. Sign in with an approved teacher account.")
        st.stop()
    st.title("👩‍🏫 Teacher Dashboard")
    st.caption("BIRTHDAY AIR · Lesson 5 · Learning analytics")
    st.info("Read-only teacher view. Includes registered student accounts in this project, not guest sessions. No recovery emails or passwords are displayed.")
    if st.button("🔄 Refresh data", key="teacher_refresh"):
        st.rerun()
    try:
        with st.spinner("Loading saved learning records..."):
            students, notes, reading, challenge = load_class_data(client)
            if verified_teacher_client() is None:
                st.error("Teacher access is no longer available.")
                st.stop()
    except Exception as exc:
        logger.warning("Teacher dashboard load failed (%s)", type(exc).__name__)
        st.error("Learning records could not be loaded. Check the teacher setup and try again.")
        return
    if not students:
        st.info("No registered student accounts yet. Approved teacher accounts are excluded.")
        return
    overview = build_overview(students, notes, reading, challenge)
    completed = int((overview["Challenge attempts"] > 0).sum())
    started = int((overview["Status"] != "No saved activity").sum())
    cols = st.columns(4)
    cols[0].metric("Registered students", len(students))
    cols[1].metric("Saved learning activity", f"{started}/{len(students)}")
    cols[2].metric("Challenge completion", f"{completed}/{len(students)}")
    cols[3].metric("Avg. latest Challenge", average_label(overview["Latest Challenge (%)"]))
    st.caption("Averages use one latest saved attempt per student; students without an attempt are excluded, not counted as zero.")
    class_tab, item_tab, student_tab = st.tabs(["Class Overview", "Question Analysis", "Student Details"])
    with class_tab:
        st.subheader("Learning progress")
        cols = st.columns(3)
        cols[0].metric("Grammar notes", int((overview["Grammar notes"] == "Submitted").sum()))
        cols[1].metric("Avg. latest Reading Check", average_label(overview["Latest Reading (%)"]))
        cols[2].metric("Total Challenge attempts", int(overview["Challenge attempts"].sum()))
        skills = pd.DataFrame({"Area": ["Grammar", "Reading"], "Average (%)": [overview["Latest Grammar (/5)"].mean() * 20, overview["Latest Reading (/5)"].mean() * 20]}).dropna()
        if not skills.empty:
            st.bar_chart(skills.set_index("Area"))
        st.subheader("Student records")
        query = st.text_input("Search Student ID", key="teacher_search").strip()
        status = st.selectbox("Learning status", ["All students", "Challenge completed", "In progress", "No saved activity"], key="teacher_status")
        filtered = overview[overview["Student ID"].str.contains(query, case=False, regex=False)]
        if status != "All students":
            filtered = filtered[filtered["Status"] == status]
        st.dataframe(filtered, hide_index=True, use_container_width=True)
        st.download_button("⬇️ Download filtered scores (CSV)", data=filtered.to_csv(index=False).encode("utf-8-sig"), file_name="lesson5_teacher_scores.csv", mime="text/csv", key="teacher_csv")
        st.caption("Keep exported student records confidential. Missing scores mean no saved attempt.")
    with item_tab:
        st.subheader("Final Challenge · Item analysis")
        st.caption("Based on each student's latest submitted attempt. Missing or unrecognized responses are excluded per question.")
        items = item_analysis(challenge)
        valid = items.dropna(subset=["Correct (%)"])
        if valid.empty:
            st.info("No saved answers to analyze yet.")
        else:
            st.bar_chart(valid.set_index("Question")[["Correct (%)"]])
            st.dataframe(items, hide_index=True, use_container_width=True)
            lowest = valid.sort_values(["Correct (%)", "Question"]).iloc[0]
            st.write(f"**Review priority:** {lowest['Question']} · {lowest['Area']} · {lowest['Correct (%)']:.1f}% correct ({int(lowest['Correct'])}/{int(lowest['Responses'])}).")
    with student_tab:
        render_individual(students, notes, reading, challenge)


render_teacher_dashboard()
