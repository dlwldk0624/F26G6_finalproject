# 🎓 Final Project: Birthday English Trip


## 1. Project Information

| Item | Description |
|---|---|
| Group | Group 6 |
| Members | 이지아, 정예원, 최동빈 |
| Selected textbook lesson | Lesson 5 |
| Lesson topic | Happy Birthday Around the World |
| Target learners | Middle School Grade 1 |
| Lesson duration | 45 minutes |
| Learning Focus 1 | Grammar |
| Learning Focus 2 | Reading |
| Streamlit website | https://birthday-english-trip.streamlit.app |
| Video tour | https://youtu.be/AAxFaIlCaRY?si=V8qWSxmfvzCPwllA |

## 2. Lesson Overview

**Birthday English Trip** is a travel-themed Streamlit web app for 1st-year middle school students based on Lesson 5, "Happy Birthday Around the World." Students inductively learn target grammar (When + dates, Why ~? / Because ~.) and read about diverse global birthday traditions through interactive tasks and instant feedback.

### Learning Objectives

By the end of the lesson, students will be able to:

- Ask and answer about birthday dates and reasons using When, ordinal numbers (1st, 2nd, 3rd, 24th), and Why ~? / Because ~.
- Read short passages about birthday traditions around the world and identify key cultural details.
- Write about their own birthday traditions using the target grammar and vocabulary.

## 3. Lesson Plan


| Stage | Time | Teacher Activities | Learner Activities | Digital Resources |
|---|---:|---|---|---|
| Introduction | 5 min | Introduce the Birthday English Trip theme and ask about students' birthdays. | Share birthdays and log into the ⁠Home⁠ page. | Streamlit App (⁠Home⁠) |
| Learning Activity 1 | 15 min | Guide the 4-stage inductive grammar flow and clarify rules on When, Why/Because, and dates. | Infer rules from examples, watch the video, write notes, and take the quiz. | Streamlit App (⁠Grammar⁠), Video, Supabase |
| Learning Activity 2 | 20 min | Preview key vocabulary and facilitate global reading comprehension checks. | Read country birthday passages and complete matching/quiz tasks. | Streamlit App (⁠Reading⁠) |
| Review and Assessment | 5 min | Review key grammar and cultural points; check student scores. | Review saved grammar notes and quiz feedback. | Streamlit App (⁠My Results⁠), Supabase |
| **Total** | **45 min** | | | |

## 4. Learning Activities

### 4.1. Learning Focus 1: Grammar

**Activity Title:** Grammar: Language Focus

**Learning Objective**

Students will inductively identify the rules for asking and answering with When / Why and expressing dates using on + Month + Ordinal (1st, 2nd, 3rd, 24th), and apply them accurately.

**Activity Description**

The ⁠Grammar⁠ page is structured around two inductive observation cards: **Observation Card A: Asking & Answering (When / Why)** and **Observation Card B: Dates & Ordinal Numbers (on + Month + Ordinal)**. For both cards, students examine example patterns first, watch the explanatory video, record their own grammar rules and example sentences (saved to Supabase), and complete an instant-feedback quiz.

**Teacher Activities**

- Introduce Observation Cards A and B, guiding students to analyze the example pairs before watching the explanatory videos.
- Monitor students as they work through both cards and scaffold common trouble spots (e.g., Why/Because pairing, preposition on + ordinal endings).

**Learner Activities**

- **Observation Card A (Asking & Answering: When / Why)** and **Observation Card B (Dates & Ordinal Numbers: on + Month + Ordinal)** to infer grammar patterns from example pairs, then watch the explanatory video to verify their rules.
- Write their own summarized grammar rules and original example sentences (saved to Supabase) and complete the instant-feedback quiz to demonstrate accurate use of *When, Why/Because*, and *on + Month + Ordinal*.

**Digital Resources**

- https://birthday-english-trip.streamlit.app/Grammar and Supabase
- The ⁠Grammar⁠ page guides self-paced inductive discovery through **Observation Cards A & B, a distraction-free full-screen study mode**, and **instant-feedback quizzes**, while Supabase saves each student's custom rules, example sentences, and quiz scores for review.

**Assessment and Feedback**

- Learners: Receive immediate automated feedback for every quiz item and compare their written rules against the video explanations.
- Teacher: Reviews saved student notes and quiz results in the database to check mastery of both Observation Cards.

### 4.2. Learning Focus 2: Reading

**Activity Title:** Reading Time

**Learning Objective**

Students will read passages about global birthday customs and answer comprehension questions.

**Activity Description**

Students explore country-by-country reading cards (e.g., Korea, China, Mexico, Australia) with vocabulary support and comprehension checks linking cultural facts to When and Why/Because.

**Teacher Activities**

- Activate background knowledge by asking students to predict birthday foods or customs in different countries.
- Support learners with unfamiliar vocabulary and prompt deeper comprehension using several questions.

**Learner Activities**

- Preview key vocabulary and read the illustrated passages about birthday customs in different countries on the ⁠Reading⁠ page.
- Complete interactive comprehension questions and matching tasks to show understanding of each country's birthday tradition and why people celebrate it that way.

**Digital Resources**

- https://birthday-english-trip.streamlit.app/Reading
- Organizes global birthday passages into clear, readable sections with vocabulary supports and immediate self-check comprehension feedback so students can read and check understanding at their own pace.

**Assessment and Feedback**

- Learners: Check their reading comprehension immediately through interactive questions with instant feedback.
- Teacher: Monitors student completion and accuracy across reading tasks to clarify misunderstood cultural details or vocabulary.

## 5. Website Structure


| Page | Main Content and Function |
|---|---|
| Home | Lesson overview, learning objectives, user login, and navigation. |
| Grammar | 4-stage inductive grammar flow (When, Why/Because, dates), personal notes, and quiz. |
| Reading | Global birthday tradition passages, vocabulary aids, and comprehension checks. |
| Final Challenge | Culminating challenge activity combining the lesson's target grammar and reading comprehension. |
| My Results | Displays the learner's saved grammar notes, quiz scores, and overall progress across the lesson. |

## 6. Video Tour

- **Video title:** App Tour Video
- **Duration:** 5 minutes
- **Language:** English
- **Video link:** https://youtu.be/AAxFaIlCaRY?si=V8qWSxmfvzCPwllA

Visitors will get a quick overview of the **Birthday English Trip** web app and see how to navigate its main pages, use key learning features like the Observation Cards, TTS reading support, and quizzes, and save their notes and scores.


## 7. Design Rationale


Consider the following questions:


- Why did you choose these two learning focuses? Grammar and Reading are the core pillars for understanding and communicating about Lesson 5 (Happy Birthday Around the World). Mastering When / Why questions and date expressions (on + Month + Ordinal) gives learners the grammatical foundation needed to read informational texts about global birthday traditions accurately.
- How are the two learning focuses connected? The target structures learned in ⁠Grammar⁠—asking when birthdays happen and why specific customs exist (Why ~? / Because ~.)—are directly recycled throughout the ⁠Reading⁠ passages and comprehension checks, and are ultimately integrated in the ⁠Final Challenge⁠ page.
- Why did you choose these particular learning activities? Instead of passive rule memorization, **Observation Card A** *(Asking & Answering: When / Why)* and **Observation Card B** *(Dates & Ordinal Numbers: on + Month + Ordinal)* guide students to discover patterns inductively before confirming them via video and writing their own notes. Pairing this with country-themed reading cards and a culminating ⁠Final Challenge⁠ builds both analytical thinking and meaningful comprehension.
- How do digital resources enhance students' learning? Built with **Streamlit** and **Supabase**, **Birthday English Trip** offers a clean, distraction-free interface (including a full-screen study mode) and instant automated quiz feedback. Database integration (⁠My Results⁠) persists each student's custom grammar rules, example sentences, and quiz scores across sessions, supporting individualized review and teacher monitoring.
- What makes your lesson suitable for the target learners? 1st-year middle school students engage well with relatable, culturally rich themes like birthdays framed as a virtual world trip. Bite-sized visual cards, scaffolded vocabulary, and self-paced interactive tasks accommodate varying proficiency levels within the same classroom.

## 8. Group Reflection


- What did your group learn from this project? We learned how to bridge English language pedagogy and educational technology—translating inductive grammar instruction and scaffolded reading into a cohesive, multipage web application. Working together also taught us how to align lesson stages and database functionality (⁠Supabase⁠) around clear learning objectives.
- What challenges did you encounter, and how did you address them? Designing a smooth, intuitive flow across multiple pages (⁠Home⁠, ⁠Grammar⁠, ⁠Reading⁠, ⁠Final Challenge⁠, ⁠My Results⁠) while keeping each student's notes and scores persistent was challenging. We addressed this by organizing grammar into two structured observation cards, adding a full-screen study mode to reduce visual clutter, and connecting Supabase for reliable user authentication and progress tracking.
- What would you improve before using this lesson in an actual classroom? Before using this lesson in an actual middle school classroom, we would add a real-time class sharing board where students can post and react to each other's birthday traditions, as well as a teacher admin dashboard to view whole-class analytics at a glance.

## 9. Resources and AI Use

### Learning Materials and References

- https://mk316.github.io/Lessons/lessons/lesson5/Lesson5.html

### Digital Tools

- Streamlit
- GitHub
- Supabase

### Generative AI

- AI tools used: Chat GPT, Gemini
- Conversation share link(s): https://share.gemini.google/dvYSu3cDhTSB
- Conversation log PDF(s): DL final.pdf(https://github.com/user-attachments/files/36094879/DL.final.pdf)


## 10. Final Project Checklist

- ✅ Selected a textbook lesson
- ✅ Identified two complementary learning focuses
- ✅ Defined clear learning objectives
- ✅ Developed a lesson plan
- ✅ Built a multipage Streamlit app
- ✅ Integrated digital learning activities
- ✅ Tested page navigation and external links
- ✅ Tested all learning activities and functions
- ✅ Checked classroom usability
- ✅ Deployed the app to Streamlit Cloud
- ✅ Created a 3–5 minute video tour in English
- ✅ Added the video link to the website
- ✅ Prepared two representative activity demonstrations
- ✅ Prepared the group presentation
- ✅ Prepared AI conversation share links and PDFs for submission
- ✅ Submit Final project link and files online

---

*Designed by Group 6*

*Digital Literacy and English Education | Fall 2026*
