
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reading Time | Birthday English Trip</title>

<style>
:root {
  --sky: #e5f5ff;
  --navy: #183453;
  --blue: #22699f;
  --purple: #6b49ac;
  --coral: #c04a52;
  --line: #d5e3ee;
  --muted: #536b80;
  --green: #21694d;
  --paper: #ffffff;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: linear-gradient(165deg, #d9efff, #f7fbff 75%);
  color: var(--navy);
  font: 17px/1.55 system-ui, -apple-system, BlinkMacSystemFont,
    "Segoe UI", sans-serif;
}

button, select {
  font: inherit;
}

button {
  cursor: pointer;
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: .65rem .9rem;
  background: white;
  color: var(--navy);
  font-weight: 650;
}

button:hover:not(:disabled) {
  background: #e9f4ff;
  border-color: #88b6d6;
}

button:disabled {
  opacity: .5;
  cursor: not-allowed;
}

button:focus-visible,
select:focus-visible,
[tabindex]:focus-visible {
  outline: 3px solid #9067dc;
  outline-offset: 3px;
}

button.primary {
  background: var(--blue);
  border-color: var(--blue);
  color: white;
}

button.primary:hover:not(:disabled) {
  background: #18557f;
}

button.accent {
  background: #f0e9ff;
  color: #563798;
  border-color: #dfd1fa;
}

button.selected {
  background: #e6efff;
  border-color: #537eb1;
}

button.correct {
  background: #e5f5eb;
  border-color: #6caf8c;
  color: var(--green);
}

button.incorrect {
  background: #fff0ef;
  border-color: #d68788;
  color: #9a383e;
}

h1, h2, h3, p {
  margin: 0;
}

h1 {
  font-size: clamp(2rem, 4vw, 3rem);
  line-height: 1.15;
}

h2 {
  font-size: clamp(1.4rem, 3vw, 1.9rem);
}

h3 {
  font-size: 1.15rem;
}

small, .muted {
  color: var(--muted);
}

[hidden] {
  display: none !important;
}

/* =========================================
   MAIN LAYOUT
========================================= */

.shell {
  max-width: 1200px;
  margin: auto;
  padding: 18px clamp(12px, 3vw, 32px) 26px;
}

.brand {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-weight: 800;
  color: var(--blue);
  margin-bottom: 16px;
}

.eyebrow {
  font-size: .82rem;
  letter-spacing: .075em;
  text-transform: uppercase;
  color: var(--purple);
  font-weight: 800;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 15px;
  margin-bottom: 18px;
}

.header p {
  margin-top: 5px;
}

.card {
  background: white;
  border: 1px solid var(--line);
  border-radius: 24px;
  padding: clamp(14px, 3vw, 30px);
  box-shadow: 0 8px 30px #244b7810;
}

/* =========================================
   STAGE NAVIGATION
========================================= */

.steps {
  display: grid;
  grid-template-columns: repeat(7, minmax(0, 1fr));
  gap: 7px;
}

.steps button {
  font-size: .86rem;
  padding: 10px 5px;
  line-height: 1.3;
  min-height: 68px;
  background: #f6f9fc;
}

.steps button[aria-current="step"] {
  background: #e6efff;
  border-color: #6a9bc7;
  color: #174c78;
}

.step-num {
  display: block;
  font-size: .8rem;
  color: var(--purple);
  margin-bottom: 3px;
}

.progress-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 14px;
  font-size: .86rem;
  color: var(--muted);
}

progress {
  width: 100%;
  height: 9px;
  accent-color: var(--purple);
}

.stage {
  margin-top: 22px;
  min-height: 350px;
}

.stage-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 14px;
}

.tip {
  background: #f4f8fd;
  border-left: 4px solid #92bce2;
  border-radius: 9px;
  padding: 12px 15px;
  margin: 12px 0 20px;
}

.guide {
  display: flex;
  align-items: center;
  gap: 10px;
  color: var(--muted);
  font-size: .9rem;
  margin-top: 22px;
}

.guide svg {
  width: 48px;
  height: 54px;
  flex: none;
}

.toolbar,
.actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  align-items: center;
  margin: 12px 0;
}

.footer-nav {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  border-top: 1px solid var(--line);
  padding-top: 18px;
  margin-top: 20px;
}

/* =========================================
   READING PASSAGE
========================================= */

.passage {
  background: #ffffff;
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: clamp(17px, 4vw, 40px);
  font-size: clamp(1.12rem, 2.1vw, 1.3rem);
  line-height: 1.85;
  max-width: 100%;
  color: var(--navy);
}

.passage p + p {
  margin-top: 1.25em;
}

/* Paragraph-by-paragraph audio */

.read-paragraph {
  padding: 12px 14px;
  border: 1px solid transparent;
  border-radius: 12px;
  transition: background .15s, border-color .15s;
}

.read-paragraph + .read-paragraph {
  margin-top: 14px;
  border-top-color: var(--line);
}

.read-paragraph.is-playing {
  background: #edf6ff;
  border-color: #85b5dc;
  box-shadow: inset 4px 0 #22699f;
}

.paragraph-tools {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 8px;
  font-size: .78rem;
  line-height: 1.35;
}

.paragraph-label {
  font-weight: 750;
  color: var(--muted);
  margin-right: auto;
}

.paragraph-tools button {
  padding: 7px 10px;
  min-height: 40px;
  font-size: .84rem;
}

.paragraph-tools button[aria-pressed="true"] {
  background: #22699f;
  color: white;
  border-color: #22699f;
}

.paragraph-state {
  color: var(--blue);
  font-weight: 700;
}

/* =========================================
   QUESTIONS AND FEEDBACK
========================================= */

.question {
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: clamp(14px, 2.5vw, 22px);
  margin: 14px 0;
}

.question h3 {
  margin-bottom: 12px;
}

.options {
  display: grid;
  gap: 8px;
}

.options button {
  text-align: left;
  font-weight: 550;
  min-height: 48px;
}

.feedback {
  border-radius: 9px;
  padding: 10px 12px;
  margin-top: 12px;
  font-size: .95rem;
}

.feedback.good {
  background: #e7f5ed;
  color: var(--green);
}

.feedback.bad {
  background: #fff0ef;
  color: #98383c;
}

.feedback.neutral {
  background: #f0eaff;
  color: #563798;
}

.score {
  background: #f2edff;
  border: 1px solid #e3d9ff;
  border-radius: 16px;
  padding: 20px;
  margin: 15px 0;
}

.score strong {
  font-size: 2rem;
  display: block;
  color: var(--purple);
}

select {
  width: 100%;
  padding: 12px;
  border: 1px solid #aebfd0;
  border-radius: 10px;
  background: #ffffff;
  color: var(--navy);
}

.match-row {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 12px;
  align-items: center;
  margin: 10px 0;
}

/* =========================================
   FIND THE GRAMMAR
========================================= */

.grammar-token {
  display: inline;
  background: #f3f6fa;
  border: 1px dashed #9caec3;
  padding: 2px 4px;
  border-radius: 5px;
  font: inherit;
  line-height: inherit;
  font-weight: inherit;
  color: inherit;
  white-space: normal;
}

.grammar-token.found {
  background: #e5f5eb;
  border: 1px solid #65a987;
  color: var(--green);
}

.grammar-token.wrong {
  background: #fff0ef;
  border-color: #c66565;
}

/* =========================================
   FULL TEXT AND FULL SCREEN
========================================= */

.overlay {
  position: fixed;
  inset: 0;
  z-index: 20;
  background: #f8fbff;
  overflow: auto;
  padding: clamp(12px, 3vw, 36px);
}

.overlay-inner {
  max-width: 1120px;
  margin: auto;
}

.overlay .passage {
  font-size: clamp(1.25rem, 2.7vw, 1.6rem);
  line-height: 1.85;
}

.overlay-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 14px;
}

.fullscreen .brand,
.fullscreen .header,
.fullscreen .guide {
  display: none;
}

.fullscreen .shell {
  max-width: none;
  padding: 10px;
}

.fullscreen .card {
  min-height: calc(100dvh - 20px);
  box-shadow: none;
}

.fullscreen .passage {
  font-size: clamp(1.2rem, 2.2vw, 1.45rem);
}

/* =========================================
   DESTINATIONS AND WORLD MAP
========================================= */

.map-layout {
  display: grid;
  grid-template-columns:
    minmax(0, 1.8fr)
    minmax(240px, 1fr);
  gap: 15px;
  align-items: start;
}

.map-frame {
  border: 1px solid var(--line);
  border-radius: 15px;
  overflow: hidden;
  background: #e7f4ff;
}

.map-frame svg {
  display: block;
  width: 100%;
  height: auto;
  touch-action: none;
  cursor: grab;
  user-select: none;
}

.map-frame svg.dragging {
  cursor: grabbing;
}

.marker {
  cursor: pointer;
  pointer-events: bounding-box;
}

.marker circle {
  fill: #c54b57;
  stroke: white;
  stroke-width: 2.5;
}

.marker text {
  fill: #173453;
  font-weight: 800;
  font-size: 13px;
  paint-order: stroke;
  stroke: #ffffff;
  stroke-width: 3px;
  stroke-linejoin: round;
}

.marker.active circle {
  fill: #6b49ac;
  stroke: #ffffff;
  stroke-width: 4;
}

.marker:focus-visible circle {
  stroke: #173453;
  stroke-width: 4;
}

.country-panel {
  border: 1px solid var(--line);
  border-radius: 15px;
  padding: 16px;
  background: white;
  min-height: 180px;
}

.country-panel p {
  margin: 9px 0;
}

/* Country flags */

.country-heading {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.country-flag {
  width: 84px;
  height: 64px;
  object-fit: contain;
  flex: none;
}

.greeting {
  font-size: 1.45rem;
  font-weight: 800;
  color: var(--purple);
  overflow-wrap: anywhere;
}

.culture {
  border-top: 1px solid var(--line);
  padding-top: 12px;
  margin-top: 14px;
}

.map-picks {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin: 10px 0;
}

.map-picks button {
  font-size: .86rem;
}

.fullmap {
  position: fixed;
  inset: 0;
  background: #f8fbff;
  z-index: 15;
  overflow: auto;
  padding: clamp(12px, 3vw, 32px);
}

.fullmap .map-layout {
  grid-template-columns:
    minmax(0, 2fr)
    minmax(250px, 1fr);
}

.fullmap .map-frame svg {
  max-height: 70dvh;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

/* =========================================
   RESPONSIVE DESIGN
========================================= */

@media (max-width: 800px) {

  .steps {
    grid-template-columns:
      repeat(4, minmax(0, 1fr));
  }

  .map-layout,
  .fullmap .map-layout {
    grid-template-columns: 1fr;
  }

  .header {
    align-items: flex-start;
    flex-direction: column;
  }

  .stage-head {
    flex-wrap: wrap;
  }

  .card {
    border-radius: 18px;
  }

  .map-frame svg {
    min-height: 185px;
  }
}

@media (max-width: 420px) {

  .steps {
    grid-template-columns:
      repeat(2, minmax(0, 1fr));
  }

  .steps button {
    min-height: 48px;
  }

  .footer-nav button {
    font-size: .83rem;
  }

  .match-row {
    grid-template-columns: 1fr;
    gap: 4px;
  }

  .brand {
    font-size: .92rem;
  }

  .read-paragraph {
    padding: 9px 4px;
  }

  .paragraph-label {
    flex-basis: 100%;
  }

  .country-flag {
    width: 70px;
    height: 54px;
  }
}
</style>
</head>

<body>

<div class="shell">

  <div class="brand">
    <span>✈ Birthday English Trip</span>
    <span aria-hidden="true">☁</span>
  </div>

  <header class="header">
    <div>
      <div class="eyebrow">
        Learning Focus 2: Reading
      </div>

      <h1>Reading Time</h1>

      <p class="muted">
        Discover birthday traditions around the world.
      </p>
    </div>
  </header>

  <main class="card" id="learningCard">

    <div class="stage-head">

      <span class="eyebrow">
        Reading journey
      </span>

      <button id="fullScreenBtn">
        ⛶ Full Screen
      </button>

    </div>

    <nav
      class="steps"
      id="steps"
      aria-label="Reading stages">
    </nav>

    <div class="progress-row">
      <span id="stageCount"></span>
      <span id="completionCount"></span>
    </div>

    <progress
      id="journeyProgress"
      max="7"
      value="0"
      aria-label="Completed stages">
    </progress>

    <section
      id="stage"
      class="stage"
      aria-label="Current learning activity">
    </section>

    <!-- Small flight attendant character -->

    <div class="guide">

      <svg viewBox="0 0 64 72" aria-hidden="true">

        <path
          d="M8 69V56Q9 46 23 43H41Q55 46 56 56V69Z"
          fill="#426caa"/>

        <path
          d="M26 43L32 56L38 43"
          fill="#ffffff"/>

        <path
          d="M23 46L41 46L32 51Z"
          fill="#ec8492"/>

        <rect
          x="27" y="36"
          width="10" height="11"
          rx="4"
          fill="#edc1a7"/>

        <path
          d="M14 28Q12 6 32 6Q52 6 50 30L48 40H16Z"
          fill="#433f51"/>

        <ellipse
          cx="32" cy="28"
          rx="16" ry="18"
          fill="#f6d0b5"/>

        <path
          d="M16 22Q17 8 32 8Q48 8 49 24Q33 22 26 15Q23 22 16 22"
          fill="#433f51"/>

        <circle
          cx="26" cy="28"
          r="1.6"
          fill="#183453"/>

        <circle
          cx="38" cy="28"
          r="1.6"
          fill="#183453"/>

        <path
          d="M28 35Q32 38 36 35"
          fill="none"
          stroke="#a9535d"
          stroke-width="1.5"
          stroke-linecap="round"/>

        <path
          d="M15 12L20 3H44L49 12Q32 17 15 12"
          fill="#426caa"/>

        <path
          d="M20 12H44"
          stroke="#f5d6a3"
          stroke-width="2"/>

        <rect
          x="42" y="54"
          width="8" height="3"
          rx="1"
          fill="#f5d6a3"/>

      </svg>

      <span id="guideText"></span>

    </div>

    <div class="footer-nav">

      <button id="prevBtn">
        ← Previous
      </button>

      <button
        id="nextBtn"
        class="primary">
        Next →
      </button>

    </div>

  </main>

</div>

<!-- FULL TEXT OVERLAY -->

<div
  id="textOverlay"
  class="overlay"
  role="dialog"
  aria-modal="true"
  aria-labelledby="fullTitle"
  hidden>

  <div class="overlay-inner">

    <div class="overlay-bar">

      <h2 id="fullTitle">
        Full Text
      </h2>

      <button id="closeText">
        ✕ Return to Reading
      </button>

    </div>

    <div
      class="toolbar"
      id="fullTools">
    </div>

    <div
      class="passage"
      id="fullPassage">
    </div>

  </div>

</div>

<script>
'use strict';

/* =========================================
   ORIGINAL READING PASSAGE
========================================= */

const PASSAGE = [

`It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.`,

`At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”`,

`The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”`,

`At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.`,

`In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”`,

`Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”`

];

/* =========================================
   STAGES AND GUIDE MESSAGES
========================================= */

const STAGES = [
  'Before Reading',
  'Read / Listen',
  'Skimming',
  'Scanning',
  'Check',
  'Find the Grammar!',
  'Destinations'
];

const GUIDES = [
  'What do you already know about birthdays?',
  'Enjoy the story. You can listen while you read.',
  'Read quickly. Look for the big idea.',
  'Find a keyword and search the text.',
  'Use the passage to support each answer.',
  'Use what you learned in Learning Focus 1.',
  'Visit all five countries and listen to their greetings!'
];

/* =========================================
   SKIMMING
========================================= */

const SKIM = [

  {
    q: 'What is the main idea of the passage?',

    o: [
      'Hajun learns about birthday traditions from different countries.',
      'Hajun learns how to cook at camp.',
      'Hajun plans a trip to Germany.'
    ],

    a: 0,

    f: 'The whole story is about Hajun’s birthday and traditions from five countries.'
  },

  {
    q: 'Which is the best title for the passage?',

    o: [
      'A Bowl of Noodles',
      'Hajun’s Birthday Around the World',
      'The Last Dinner at Camp'
    ],

    a: 1,

    f: 'This title covers the whole celebration, not just one event.'
  }

];

/* =========================================
   SCANNING
========================================= */

const SCAN = [

  {
    q: 'When is Hajun’s birthday?',
    o: ['July 14th', 'July 15th', 'July 16th'],
    a: 1,
    f: 'Paragraph 1: “Tomorrow is July 15th.”'
  },

  {
    q: 'How old is Hajun on his birthday?',
    o: ['Twelve', 'Thirteen', 'Fourteen'],
    a: 1,
    f: 'Paragraph 2: “You’re thirteen tomorrow!”'
  },

  {
    q: 'Who suggests having a party for Hajun?',
    o: ['Diego', 'Lucas', 'Mei'],
    a: 0,
    f: 'Paragraph 1: Diego suggests having a party for Hajun.'
  },

  {
    q: 'What does the camp cook give Hajun?',
    o: ['A cake', 'Long noodles', 'Seaweed soup'],
    a: 2,
    f: 'Paragraph 3: The camp cook gives him a bowl of seaweed soup.'
  },

  {
    q: 'Which country is connected with the piñata?',
    o: ['Brazil', 'Mexico', 'China'],
    a: 1,
    f: 'Paragraph 5: Diego says that people in Mexico hit a piñata at birthday parties.'
  },

  {
    q: 'How many candles are on the cake?',
    o: ['Five', 'Fifteen', 'Thirteen'],
    a: 2,
    f: 'Paragraph 6: The friends bring a cake with thirteen candles.'
  }

];

/* =========================================
   READING CHECK
========================================= */

const CHECK = [

  {
    type: 'choice',

    q: 'Why does Lena stop Mei at dinner?',

    o: [
      'She wants to eat the cake first.',
      'An early birthday greeting brings bad luck in Germany.',
      'She does not know Hajun’s age.'
    ],

    a: 1,

    f: 'Lena explains that an early “happy birthday” brings bad luck in Germany.'
  },

  {
    type: 'choice',

    q: 'True or False: Long noodles mean a long life, so Hajun should not cut them.',

    o: ['True', 'False'],

    a: 0,

    f: 'Mei says long noodles mean a long life and tells Hajun not to cut them.'
  },

  {
    type: 'match',

    q: 'Match each country with its birthday tradition.',

    rows: [
      'Korea',
      'Mexico',
      'Brazil'
    ],

    o: [
      'Hitting a piñata',
      'Pulling the birthday person’s ear',
      'Eating seaweed soup'
    ],

    a: [2, 0, 1],

    f: 'Paragraphs 3 and 5 connect Korea with seaweed soup, Mexico with a piñata, and Brazil with ear pulling.'
  },

  {
    type: 'select',

    q: 'Which sequence shows what happened on Hajun’s birthday?',

    o: [
      'Long noodles → seaweed soup → piñata',
      'Seaweed soup → long noodles → piñata',
      'Piñata → long noodles → seaweed soup'
    ],

    a: 1,

    f: 'He gets soup in the morning, eats noodles at lunch, and hits a piñata in the evening.'
  },

  {
    type: 'choice',

    q: 'What makes this birthday special for Hajun?',

    o: [
      'He celebrates traditions from five countries.',
      'He leaves camp to visit five countries.',
      'He learns to make a piñata by himself.'
    ],

    a: 0,

    f: 'Hajun says, “This is my best birthday! I have birthday traditions from five countries.”'
  }

];

/* =========================================
   FIND THE GRAMMAR
========================================= */

const GRAMMAR = [

  {
    target: 'July 15th',

    q: 'Find the date of Hajun’s birthday. It contains an ordinal number.',

    f: 'July 15th contains the ordinal number 15th.'
  },

  {
    target: 'Why not?',

    q: 'Find the Why question Mei asks when Lena stops her.',

    f: '“Why not?” asks for the reason Lena says not to greet Hajun early.'
  },

  {
    target: 'Because in Germany, an early ‘happy birthday’ brings bad luck',

    q: 'Find the Because expression that explains Lena’s reason.',

    f: 'Because introduces the reason for waiting until the birthday.'
  },

  {
    target: 'Why?',

    q: 'Find the short Why question Lucas asks about seaweed soup.',

    f: '“Why?” asks for the reason behind the seaweed soup tradition.'
  },

  {
    target: 'Because mothers eat it after they have a baby.',

    q: 'Find the Because sentence that answers Lucas’s question.',

    f: 'Because introduces the reason Hajun gives about seaweed soup.'
  },

  {
    target: 'Why are they so long?',

    q: 'Find Hajun’s Why question about the noodles.',

    f: 'Hajun uses Why to ask about the length of the noodles.'
  }

];

const DISTRACTORS = [
  'Tomorrow',
  'thirteen tomorrow',
  'At lunch',
  'In the evening',
  'Finally',
  'thirteen candles'
];

/* =========================================
   COUNTRY FLAGS

   Embedded flag graphics.
   No separate image files are required.
========================================= */

const FLAGS = {

  de: "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAGEAAABICAMAAADRe2tvAAABIFBMVEUAAADbAAD+xwAAAADiAAD5uwDRpwCvAADHmQD+0gC5iwC+kQCNAAACAQAsAAAAAAAAAAAAAABPAABqAAAAAAD//wAAAADnRgCthgDpXAD2mwB/fwDhJgDvdgD0qQCrhQDkOADtaADyhQDdFgDAjgDcsgCYdACYdgCceAC2fwC8lQCZdACZmQDMmQAbGQB5WwB3XACOagCyhgC3jAD/vwBHNwBaRgBVVQB4XACCXwCObACFZQCddQC2FwCqVQC7aACqhAC1kAD/AAD/zAAdHQAkHgAxJwA6LABfSgB/PwBgRgBlTgB/YgCDaQCBZACwLAC9WAChfAChfwChewCsfwC+lgC1kAC1kADfJQDfMADBlQDHnADJoADhGwAAAAAAAADobxuiAAAAYHRSTlP+//8B///+//3/+/z/LP/RUK7//5IBcf/S//8C////hv///////0uvzASqlgUFGC1xTzW6BDVUA1JgLZZr/wP/c5gBBSMqGjkYBDpERh18//8xcJPcX2HC//86qar/AAA/2GfCAAADF0lEQVR42u2ZB3PiMBCFkYlsx8YGTDMGQgmd49J7cqnXe+///2/cSnK3DzDEc8McbyYBwep9+1YenAmJZECKomRMwVMluZAy6YRnWcxns+mEV+l0Nl8sZuZBKUVi5qwC3iGkTAROJss2Mvv8ZHcPaRYO9GtvsLJE1F9HB2fom0aU9sNGl86C8lTwJL2I2UorrbTSSv+3VFXVtByVpmmqupiblvJ4a7mUgBBacwmWSEilcnOhVPATHFhOCFh7aEgQIoFULYXWBItAFszV6++W9QZLNLV70i8UU4Jq2QcCTOAgEigsEZwiGzUtJwSgrfmEpstVCsOzJQgIeRwIQUDe+c8ECGGFb6YEIfSE70n/goBQzAS09ASE4iUgtOwEhJaegOImoBUhGuF+z0RIhWX4XW00SlSNRnVzQcLbS5PAGNVSs2VgjDlbsNgwWrVmaT5U41IU7QzVcmuDW7fE/Nfda2wQUHVm983vtQ0sim1KQI2mwbmcw0Xfx0arWZ6e6FupZpCuZJrhokybZx7cNDEOGV05/JQ2S2VonoMiTAhy4uKdaNvPAHBA7JwIqtYsUzVrLcPA9gHSDLKc4Du8f/zR5d9rXSuMwDsE7r6FJS+Bi5vAxUKQHEIM/kCQbEIcAUCxEsj16iLEk8CVIS5AfASMfQRu2QgYx0zAkwjrvgKq+QlcgIA7PJHoFX2tMyPJbY95UZLa9rWEeUcd3isHNTWSFRvu72JbkuCHZTDtO5iXJf3r8Nfwug66Hv4c7um6LsmeaAyEwz6G2I2B/PkgyjAgUfw0epxwtSr16p9fHQT/3/+i++Vq1OtLDkY2h+c/J7IkNeDebotS//wumbQIYm9795lpWbgdjB+AxoPbQsEGPXz9/nj7TKf2lAT3L1kMSKK9w4N+tgW7BoTQ4eXhoek9rhxVfBEqlUeDfTfpcHsEswMfMxKAJFMWRN9785T6VWgG/YPCVoWJX7zcQIFToRwcX9U/9vp9y9b07vdG9fOXrN3KDXlI6Dvwe/8owjdUkGnsJNo63f3R7XZPTnZ2urunW0/Yy/vP7Yo/14Bi35B8dSAAAAAASUVORK5CYII=",

  kr: "data:image/png;base64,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",

  cn: "data:image/png;base64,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",

  mx: "data:image/png;base64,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",

  br: "data:image/png;base64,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"

};

/* =========================================
   DESTINATION DATA
========================================= */

const COUNTRIES = [

  {
    id: 'de',
    name: 'Germany',
    x: 476,
    y: 85,
    dx: 0,
    dy: -15,
    anchor: 'middle',

    tradition:
      'An early birthday greeting brings bad luck.',

    evidence:
      '“Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says.',

    greeting: 'Alles Gute zum Geburtstag!',
    lang: 'de-DE',
    language: 'German'
  },

  {
    id: 'kr',
    name: 'Korea',
    x: 769,
    y: 122,
    dx: 12,
    dy: -12,
    anchor: 'start',

    tradition:
      'People eat seaweed soup on birthdays. It reminds people of their moms.',

    evidence:
      '“In Korea, we eat seaweed soup on our birthday,” Hajun says.',

    greeting: '생일 축하해요!',
    lang: 'ko-KR',
    language: 'Korean'
  },

  {
    id: 'cn',
    name: 'China',
    x: 710,
    y: 125,
    dx: -12,
    dy: 20,
    anchor: 'end',

    tradition:
      'People eat long noodles on birthdays. Long noodles mean a long life.',

    evidence:
      '“In China, we eat long noodles on birthdays.”',

    greeting: '生日快乐！',
    lang: 'zh-CN',
    language: 'Mandarin Chinese'
  },

  {
    id: 'mx',
    name: 'Mexico',
    x: 195,
    y: 155,
    dx: 0,
    dy: -15,
    anchor: 'middle',

    tradition:
      'People hit a piñata at birthday parties.',

    evidence:
      '“In Mexico, we hit a piñata at birthday parties.”',

    greeting: '¡Feliz cumpleaños!',
    lang: 'es-MX',
    language: 'Spanish'
  },

  {
    id: 'br',
    name: 'Brazil',
    x: 320,
    y: 238,
    dx: 0,
    dy: 24,
    anchor: 'middle',

    tradition:
      'People pull the birthday person’s ear once for each year.',

    evidence:
      '“In Brazil, we pull the birthday person’s ear, once for each year!”',

    greeting: 'Feliz aniversário!',
    lang: 'pt-BR',
    language: 'Brazilian Portuguese'
  }

];

/* =========================================
   EMBEDDED WORLD MAP
   Simplified Natural Earth land outlines
========================================= */

const LAND = `M255,192 248,194 231,179 191,167 163,133 176,155 170,151 139,112 143,90 115,67 71,65 73,59 54,73 38,76 57,65 37,61 48,51 30,48 46,47 33,42 59,34 210,44 215,33 232,45 236,38 247,41 214,60 219,70 244,75 250,84 259,71 255,57 265,56 281,67 289,62 311,79 284,87 272,95 287,89 289,97 292,98 296,98 299,95 300,98 282,100 259,115 261,124 247,134 249,149 234,136 207,144 210,165 232,159 228,173 241,174 244,190 258,191 271,181 271,190 275,182 295,186 294,188 307,198 322,202 329,216 362,226 348,267 331,275 315,298 304,297 308,305 287,315 285,333 280,343 276,343 273,345 272,347 263,343 261,329 268,318 275,262 247,228 255,192Z M25,48 0,50 0,40 25,48Z M195,40 167,41 157,38 169,37 151,34 181,29 195,40Z M161,29 142,35 135,33 138,27 161,29Z M430,202 406,176 408,158 435,123 474,119 476,128 498,137 504,130 534,135 540,121 519,121 515,114 554,109 542,99 548,94 535,102 527,96 522,110 507,112 506,121 483,98 496,112 490,118 472,102 458,105 445,121 428,120 427,105 447,102 439,91 470,79 471,70 477,77 499,76 508,65 523,62 503,61 510,47 495,56 490,72 464,66 462,58 498,38 520,35 553,44 533,46 543,53 560,47 559,41 621,42 617,35 625,30 632,32 631,47 637,30 654,33 651,28 711,18 735,23 724,27 767,29 778,36 801,30 900,40 900,50 894,51 898,57 859,63 842,85 840,71 861,56 805,65 788,76 803,82 796,97 769,113 773,125 766,127 763,114 753,115 754,110 745,114 756,119 748,125 754,142 740,156 715,163 723,179 713,191 700,179 698,189 711,209 696,193 693,170 685,172 679,156 651,173 644,193 632,159 616,149 570,138 579,152 591,147 600,157 588,169 559,181 531,138 557,183 578,186 548,224 550,253 514,297 496,298 488,280 471,201 430,202Z M443,78 436,68 442,66 454,84 436,87 443,78Z M248,32 295,45 280,47 285,58 254,51 267,42 224,32 244,28 248,32Z M398,6 370,7 419,9 400,12 406,12 396,21 402,27 384,37 394,37 350,49 342,62 321,53 315,45 323,38 313,38 322,36 304,24 267,17 299,7 398,6Z M221,8 268,4 295,6 249,22 226,21 238,19 233,12 245,11 221,8Z M573,243 568,275 560,275 561,253 573,243Z M710,225 703,219 688,199 710,212 715,220 710,225Z M747,210 740,223 730,221 722,211 743,195 747,210Z M622,21 596,27 589,32 594,36 579,34 589,25 622,21Z M778,291 738,298 734,269 781,240 791,242 789,250 801,257 806,239 834,283 825,306 816,310 778,291Z M776,215 827,239 794,234 795,226 776,215Z M750,214 758,214 758,226 747,220 750,211 752,209 763,209 750,214Z M801,125 788,126 777,128 777,135 774,129 803,109 801,125Z`;

/* =========================================
   APPLICATION UTILITIES
========================================= */

const $ = id =>
  document.getElementById(id);

const esc = s =>
  String(s).replace(
    /[&<>"']/g,
    c => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;'
    }[c])
  );

const passageHTML = () =>
  PASSAGE.map(
    p => `<p>${esc(p)}</p>`
  ).join('');

/* Generate independent paragraph controls */

function audioPassageHTML() {

  return PASSAGE.map((p, i) => `

    <section
      class="read-paragraph"
      data-paragraph="${i}">

      <div class="paragraph-tools">

        <span class="paragraph-label">
          Paragraph ${i + 1}
        </span>

        <button
          data-play-paragraph="${i}"
          aria-label="Listen to paragraph ${i + 1}"
          aria-pressed="false">

          ▶ Listen

        </button>

        <button
          data-paragraph-pause="${i}"
          aria-label="Pause paragraph ${i + 1}"
          disabled>

          Ⅱ Pause

        </button>

        <button
          data-paragraph-stop="${i}"
          aria-label="Stop paragraph ${i + 1}"
          disabled>

          ■ Stop

        </button>

        <span
          class="paragraph-state"
          aria-live="polite">
        </span>

      </div>

      <p>${esc(p)}</p>

    </section>

  `).join('');

}

/* =========================================
   APPLICATION STATE
========================================= */

const state = {

  stage: 0,

  done: new Set(),

  prediction: null,

  skim: {
    i: 0,
    answers: []
  },

  scan: {
    i: 0,
    answers: []
  },

  check: {
    i: 0,
    answers: [],
    result: null
  },

  grammar: 0,

  found: new Set(),

  country: null,

  visited: new Set(),

  full: false,

  mapFull: false,

  view: {
    x: 0,
    y: 0,
    w: 900,
    h: 365
  }

};

/* =========================================
   NAVIGATION AND PROGRESS
========================================= */

function updateProgress() {

  $('stageCount').textContent =
    `Stage ${state.stage + 1} of 7`;

  $('completionCount').textContent =
    `${state.done.size}/7 completed`;

  $('journeyProgress').value =
    state.done.size;

  $('steps')
    .querySelectorAll('button')
    .forEach((b, i) => {

      b.querySelector('.step-num').textContent =

        state.done.has(i)
          ? '✓ ' + (i + 1)
          : i + 1;

      if (i === state.stage) {

        b.setAttribute(
          'aria-current',
          'step'
        );

      } else {

        b.removeAttribute('aria-current');

      }

    });

}

function done(i) {

  state.done.add(i);

  updateProgress();

}

function titleHTML(t, sub = '') {

  return `

    <div class="stage-head">

      <h2>${esc(t)}</h2>

      ${
        state.stage >= 2 &&
        state.stage <= 5

        ? '<button class="accent" data-full-text>Full Text</button>'

        : ''
      }

    </div>

    ${
      sub

      ? `<p class="tip">${esc(sub)}</p>`

      : ''
    }

  `;

}

function setStage(i) {

  if (i < 0 || i >= STAGES.length) {
    return;
  }

  if (state.stage === 1 && i === 2) {
    done(1);
  }

  stopSpeech();

  state.stage = i;

  state.mapFull = false;

  render();

  $('stage')
    .querySelector('h2')
    ?.focus({ preventScroll: true });

}

function render() {

  updateProgress();

  $('prevBtn').disabled =
    state.stage === 0;

  $('nextBtn').disabled =
    state.stage === 6;

  $('nextBtn').textContent =

    state.stage === 6

      ? 'Journey complete'

      : `Next: ${STAGES[state.stage + 1]} →`;

  $('guideText').textContent =
    GUIDES[state.stage];

  [

    renderBefore,

    renderRead,

    () => renderQuiz('skim', SKIM, 2),

    () => renderQuiz('scan', SCAN, 3),

    () => renderQuiz('check', CHECK, 4),

    renderGrammar,

    renderMap

  ][state.stage]();

  $('stage')
    .querySelector('h2')
    ?.setAttribute('tabindex', '-1');

  $('stage')
    .querySelectorAll('[data-full-text]')
    .forEach(b => {

      b.onclick = openText;

    });

}

STAGES.forEach((s, i) => {

  const b =
    document.createElement('button');

  b.innerHTML = `

    <span class="step-num">
      ${i + 1}
    </span>

    ${esc(s)}

  `;

  b.onclick = () => setStage(i);

  $('steps').append(b);

});

$('prevBtn').onclick =
  () => setStage(state.stage - 1);

$('nextBtn').onclick =
  () => setStage(state.stage + 1);

/* =========================================
   STAGE 1: BEFORE READING
========================================= */

function renderBefore() {

  const options = [

    'Birthday foods and wishes',

    'School lessons and homework',

    'Sports and outdoor games'

  ];

  $('stage').innerHTML =

    titleHTML(

      'Before Reading',

      'Think about birthdays. You do not need to know the story yet.'

    ) +

    `

    <div class="question">

      <h3>Think and share</h3>

      <p>

        What do you usually do on your birthday?

        Tell a partner one thing.

      </p>

    </div>

    <div class="question">

      <h3>Make a prediction</h3>

      <p>

        Read the topic:
        Birthday traditions around the world.

        What might you read about?

      </p>

      <div
        class="options"
        style="margin-top:12px">

        ${options.map((o, i) => `

          <button

            data-predict="${i}"

            aria-pressed="${state.prediction === i}">

            ${esc(o)}

          </button>

        `).join('')}

      </div>

      <p

        id="predictionFeedback"

        class="feedback neutral"

        aria-live="polite"

        ${state.prediction === null ? 'hidden' : ''}>

        Keep your prediction in mind.

        Let’s read and find out!

      </p>

    </div>

    `;

  $('stage')
    .querySelectorAll('[data-predict]')
    .forEach(b => {

      b.classList.toggle(

        'selected',

        Number(b.dataset.predict) ===
        state.prediction

      );

      b.onclick = () => {

        state.prediction =
          Number(b.dataset.predict);

        done(0);

        $('stage')
          .querySelectorAll('[data-predict]')
          .forEach(x => {

            const on =

              Number(x.dataset.predict) ===
              state.prediction;

            x.classList.toggle('selected', on);

            x.setAttribute(
              'aria-pressed',
              on
            );

          });

        $('predictionFeedback').hidden =
          false;

      };

    });

}

/* =========================================
   TEXT-TO-SPEECH SYSTEM

   Supports:
   - Entire passage
   - Individual paragraphs
   - Pause and resume
   - Stop
   - Paragraph highlighting
   - Multilingual greetings
========================================= */

const speech = window.speechSynthesis;

let speechToken = 0;

let paused = false;

let active = false;

let currentUtterance = null;

let currentParagraph = null;

let speechMode = null;

let lastStatus = 'Ready to listen.';

/* Update audio controls and highlighting */

function speechStatus(message) {

  lastStatus = message;

  document
    .querySelectorAll('[data-speech-status]')
    .forEach(el => {

      el.textContent = message;

    });

  document
    .querySelectorAll('[data-pause]')
    .forEach(b => {

      b.textContent =

        paused
          ? '▶ Resume'
          : 'Ⅱ Pause';

      b.disabled = !active;

    });

  document
    .querySelectorAll('[data-stop]')
    .forEach(b => {

      b.disabled = !active;

    });

  document
    .querySelectorAll('[data-paragraph]')
    .forEach(row => {

      const n =
        Number(row.dataset.paragraph);

      const on =

        active &&
        currentParagraph === n;

      row.classList.toggle(
        'is-playing',
        on
      );

      row
        .querySelector('[data-play-paragraph]')
        .setAttribute(
          'aria-pressed',
          String(on)
        );

      const pauseButton =
        row.querySelector(
          '[data-paragraph-pause]'
        );

      pauseButton.disabled = !on;

      pauseButton.textContent =

        on && paused

          ? '▶ Resume'

          : 'Ⅱ Pause';

      pauseButton.setAttribute(

        'aria-label',

        `${on && paused ? 'Resume' : 'Pause'} paragraph ${n + 1}`

      );

      row
        .querySelector('[data-paragraph-stop]')
        .disabled = !on;

      row
        .querySelector('.paragraph-state')
        .textContent =

        on

          ? (
              paused
                ? 'Paused'
                : 'Playing…'
            )

          : '';

    });

}

/* Stop all audio */

function stopSpeech() {

  speechToken++;

  active = false;

  paused = false;

  currentParagraph = null;

  speechMode = null;

  if (speech) {

    speech.cancel();

    if (speech.paused) {
      speech.resume();
    }

  }

  currentUtterance = null;

  speechStatus('Audio stopped.');

}

/* Play a single paragraph, multiple paragraphs,
   or a destination greeting */

function speak(

  parts,

  lang,

  rate = .9,

  paragraphs = null

) {

  if (
    !speech ||
    !window.SpeechSynthesisUtterance
  ) {

    speechStatus(
      'Audio is not supported in this browser.'
    );

    return;

  }

  stopSpeech();

  const token = speechToken;

  let i = 0;

  active = true;

  speechMode =

    paragraphs
      ? 'reading'
      : 'greeting';

  const voices =
    speech.getVoices();

  const voice =

    voices.find(

      v =>
        v.lang.toLowerCase() ===
        lang.toLowerCase()

    )

    ||

    voices.find(

      v =>
        v.lang
          .split('-')[0]
          .toLowerCase()

        ===

        lang
          .split('-')[0]
          .toLowerCase()

    );

  const note =

    voice

      ? ''

      : ' (Voice availability depends on your device.)';

  function playNext() {

    if (token !== speechToken) {
      return;
    }

    if (i >= parts.length) {

      active = false;

      paused = false;

      currentParagraph = null;

      speechMode = null;

      currentUtterance = null;

      speechStatus('Audio finished.');

      return;

    }

    currentParagraph =

      paragraphs

        ? paragraphs[i]

        : null;

    const u =
      new SpeechSynthesisUtterance(
        parts[i++]
      );

    currentUtterance = u;

    u.lang = lang;

    u.rate = rate;

    if (voice) {
      u.voice = voice;
    }

    u.onend = playNext;

    u.onerror = () => {

      if (token !== speechToken) {
        return;
      }

      active = false;

      paused = false;

      currentParagraph = null;

      speechMode = null;

      currentUtterance = null;

      speechStatus(

        'Audio could not play. Check your browser voice settings.'

      );

    };

    speech.speak(u);

    speechStatus(

      (

        currentParagraph === null

          ? 'Playing audio…'

          : `Playing paragraph ${currentParagraph + 1} of ${PASSAGE.length}…`

      ) + note

    );

  }

  playNext();

}

/* Pause and resume */

function togglePause() {

  if (!speech || !active) {
    return;
  }

  paused = !paused;

  if (paused) {

    speech.pause();

  } else {

    speech.resume();

  }

  speechStatus(

    (paused ? 'Paused' : 'Playing') +

    (

      currentParagraph === null

        ? ' audio.'

        : ` paragraph ${currentParagraph + 1} of ${PASSAGE.length}.`

    )

  );

}

/* Audio toolbar */

function audioHTML(fullTextButton = false) {

  return `

    <button
      class="primary"
      data-listen>

      ▶ Listen to all

    </button>

    <button
      data-pause
      disabled>

      Ⅱ Pause

    </button>

    <button
      data-stop
      disabled>

      ■ Stop

    </button>

    ${

      fullTextButton

        ? '<button class="accent" data-full-text>Full Text</button>'

        : ''

    }

    <small

      data-speech-status

      aria-live="polite">

      Ready to listen.

    </small>

  `;

}

/* Connect all audio buttons */

function bindAudio(root) {

  /* Play the entire passage */

  root
    .querySelectorAll('[data-listen]')
    .forEach(b => {

      b.onclick = () =>

        speak(

          PASSAGE,

          'en-US',

          .9,

          PASSAGE.map((_, i) => i)

        );

    });

  /* Main Pause / Resume */

  root
    .querySelectorAll('[data-pause]')
    .forEach(b => {

      b.onclick = togglePause;

    });

  /* Main Stop */

  root
    .querySelectorAll('[data-stop]')
    .forEach(b => {

      b.onclick = stopSpeech;

    });

  /* Individual paragraph playback */

  root
    .querySelectorAll('[data-play-paragraph]')
    .forEach(b => {

      b.onclick = () => {

        const i =
          Number(b.dataset.playParagraph);

        speak(

          [PASSAGE[i]],

          'en-US',

          .9,

          [i]

        );

      };

    });

  /* Individual paragraph Pause / Resume */

  root
    .querySelectorAll('[data-paragraph-pause]')
    .forEach(b => {

      b.onclick = () => {

        if (

          currentParagraph ===

          Number(b.dataset.paragraphPause)

        ) {

          togglePause();

        }

      };

    });

  /* Individual paragraph Stop */

  root
    .querySelectorAll('[data-paragraph-stop]')
    .forEach(b => {

      b.onclick = () => {

        if (

          currentParagraph ===

          Number(b.dataset.paragraphStop)

        ) {

          stopSpeech();

        }

      };

    });

  speechStatus(lastStatus);

}

/* =========================================
   STAGE 2: READ / LISTEN
========================================= */

function renderRead() {

  $('stage').innerHTML =

    titleHTML(

      'Read / Listen',

      'Read the story. Listen to all six paragraphs, or play any paragraph on its own.'

    ) +

    `

    <div class="toolbar">

      ${audioHTML(true)}

    </div>

    <article

      class="passage"

      aria-label="Original reading passage">

      ${audioPassageHTML()}

    </article>

    <div class="actions">

      <button
        class="primary"
        id="readDone">

        I finished reading ✓

      </button>

    </div>

    `;

  bindAudio($('stage'));

  $('readDone').onclick = () => {

    done(1);

    setStage(2);

  };

}

/* =========================================
   FULL TEXT MODE
========================================= */

let previousFocus = null;

function openText() {

  previousFocus =
    document.activeElement;

  $('fullPassage').innerHTML =
    audioPassageHTML();

  $('fullTools').innerHTML =
    audioHTML();

  $('textOverlay').hidden =
    false;

  $('learningCard').inert =
    true;

  bindAudio($('textOverlay'));

  $('closeText').focus();

}

function closeText() {

  if (state.stage !== 1) {

    stopSpeech();

  }

  $('textOverlay').hidden =
    true;

  $('learningCard').inert =
    false;

  previousFocus?.focus();

}

$('closeText').onclick =
  closeText;

/* =========================================
   FULL SCREEN MODE
========================================= */

function syncFull(on) {

  state.full = on;

  document.body.classList.toggle(

    'fullscreen',

    on

  );

  $('fullScreenBtn').textContent =

    on

      ? '✕ Exit Full Screen'

      : '⛶ Full Screen';

}

$('fullScreenBtn').onclick =
  async () => {

    if (state.full) {

      syncFull(false);

      if (document.fullscreenElement) {

        try {

          await document.exitFullscreen();

        } catch {}

      }

      return;

    }

    syncFull(true);

    if (

      document.documentElement
        .requestFullscreen

    ) {

      try {

        await document.documentElement
          .requestFullscreen();

      } catch {

        /*
          CSS focus mode remains available
          in restricted Streamlit iframes.
        */

      }

    }

  };

document.addEventListener(

  'fullscreenchange',

  () => {

    if (

      !document.fullscreenElement &&

      state.full

    ) {

      syncFull(false);

    }

  }

);

/* Keyboard accessibility */

document.addEventListener(

  'keydown',

  e => {

    if (e.key === 'Escape') {

      if (!$('textOverlay').hidden) {

        closeText();

        return;

      }

      if (state.mapFull) {

        setFullMap(false);

        return;

      }

      if (

        state.full &&

        !document.fullscreenElement

      ) {

        syncFull(false);

      }

    }

    if (

      e.key === 'Tab' &&

      !$('textOverlay').hidden

    ) {

      const els = [

        ...$('textOverlay')
          .querySelectorAll(
            'button:not(:disabled)'
          )

      ];

      if (

        e.shiftKey &&

        document.activeElement === els[0]

      ) {

        e.preventDefault();

        els.at(-1).focus();

      } else if (

        !e.shiftKey &&

        document.activeElement ===
          els.at(-1)

      ) {

        e.preventDefault();

        els[0].focus();

      }

    }

  }

);

/* =========================================
   READING CHECK SCORE
========================================= */

function isCorrect(q, answer) {

  return q.type === 'match'

    ? q.a.every(

        (a, i) => answer[i] === a

      )

    : answer === q.a;

}

function saveCheckResult() {

  const score =

    state.check.answers
      .filter(a => a.correct)
      .length;

  const record = {

    schema_version: 1,

    activity_id:
      'birthday-english-trip-reading-check',

    attempt_id:

      globalThis.crypto?.randomUUID?.()

      ||

      `attempt-${Date.now()}-${Math.random()
        .toString(36)
        .slice(2)}`,

    score,

    max_score: CHECK.length,

    percentage:

      Math.round(
        score / CHECK.length * 100
      ),

    completed_at:

      new Date().toISOString(),

    answers:

      state.check.answers.map(
        (a, i) => ({

          question_id: `check-${i + 1}`,

          answer: a.answer,

          correct: a.correct

        })
      )

  };

  state.check.result = record;

  try {

    localStorage.setItem(

      'birthdayTrip.readingCheck.latest',

      JSON.stringify(record)

    );

  } catch {}

  window.dispatchEvent(

    new CustomEvent(

      'reading-check-complete',

      {
        detail: record
      }

    )

  );

  /*
    Future authenticated Supabase integration:

    1. Obtain the verified authenticated user ID.
    2. Associate this score record with that user.
    3. Insert the score using Supabase.
    4. Apply Row Level Security.

    Actual database saving is not connected yet.
  */

}

/* =========================================
   STAGES 3, 4 AND 5

   Skimming
   Scanning
   Reading Check
========================================= */

function renderQuiz(

  key,

  questions,

  stageIndex

) {

  const s = state[key];

  const total = questions.length;

  const label = STAGES[stageIndex];

  const tips = {

    skim:

      'Skimming = Reading quickly to understand the main idea.',

    scan:

      'Scanning = Looking for specific information.',

    check:

      'Read each question carefully. You can open Full Text at any time.'

  };

  const answered =
    s.answers.length;

  const score =
    s.answers.filter(a => a.correct).length;

  let html =

    titleHTML(label, tips[key]) +

    `

    <div class="progress-row">

      <span>

        ${answered} of ${total} answered

      </span>

      <span>

        ${

          key === 'check'

            ? `${score} correct so far`

            : ''

        }

      </span>

    </div>

    <progress

      max="${total}"

      value="${answered}"

      aria-label="Question progress">

    </progress>

    `;

  /* Results screen */

  if (s.i >= total) {

    html += `

      <div class="score">

        <h3>

          ${

            key === 'check'

              ? 'Reading Check score'

              : 'Activity complete'

          }

        </h3>

        <strong>

          ${score} / ${total}

        </strong>

        <p>

          ${Math.round(score / total * 100)}% ·

          ${

            score === total

              ? 'Excellent work!'

              : 'Review the text and try again.'

          }

        </p>

        ${

          key === 'check'

            ? `

              <small>

                First-attempt answers are scored.

                Each matching question is worth one point.

                The latest completed score is prepared
                for future authenticated saving.

              </small>

            `

            : ''

        }

      </div>

      <button id="retryQuiz">

        ↻ Try again

      </button>

    `;

    $('stage').innerHTML = html;

    $('retryQuiz').onclick = () => {

      state[key] = {

        i: 0,

        answers: [],

        ...(

          key === 'check'

            ? { result: null }

            : {}

        )

      };

      state.done.delete(stageIndex);

      render();

    };

    $('stage')
      .querySelector('[data-full-text]')
      .onclick = openText;

    return;

  }

  const q = questions[s.i];

  const a = s.answers[s.i];

  html += `

    <div class="question">

      <h3
        tabindex="-1"
        id="questionHeading">

        ${s.i + 1}. ${esc(q.q)}

      </h3>

  `;

  /* Matching questions */

  if (q.type === 'match') {

    html +=

      q.rows.map((r, i) => `

        <label class="match-row">

          <span>${esc(r)}</span>

          <select

            data-match="${i}"

            ${a ? 'disabled' : ''}>

            <option value="">

              Choose a tradition

            </option>

            ${q.o.map((o, j) => `

              <option

                value="${j}"

                ${

                  a && a.answer[i] === j

                    ? 'selected'

                    : ''

                }>

                ${esc(o)}

              </option>

            `).join('')}

          </select>

        </label>

      `).join('')

      +

      `

      <button

        id="submitMatch"

        class="primary"

        ${a ? 'disabled' : ''}>

        Check answers

      </button>

      `;

  }

  /* Short-answer selection questions */

  else if (q.type === 'select') {

    html += `

      <label
        class="sr-only"
        for="shortSelect">

        Choose the correct sequence

      </label>

      <select

        id="shortSelect"

        ${a ? 'disabled' : ''}>

        <option value="">

          Choose an answer

        </option>

        ${q.o.map((o, j) => `

          <option

            value="${j}"

            ${

              a && a.answer === j

                ? 'selected'

                : ''

            }>

            ${esc(o)}

          </option>

        `).join('')}

      </select>

      <div class="actions">

        <button

          id="submitSelect"

          class="primary"

          ${a ? 'disabled' : ''}>

          Check answer

        </button>

      </div>

    `;

  }

  /* Multiple choice and True / False */

  else {

    html += `

      <div class="options">

        ${q.o.map((o, j) => `

          <button

            data-answer="${j}"

            ${a ? 'disabled' : ''}

            class="${

              a

                ? (

                    j === q.a

                      ? 'correct'

                      : j === a.answer

                        ? 'incorrect'

                        : ''

                  )

                : ''

            }">

            ${esc(o)}

          </button>

        `).join('')}

      </div>

    `;

  }

  /* Immediate feedback */

  if (a) {

    html += `

      <div

        class="feedback ${a.correct ? 'good' : 'bad'}"

        role="status"

        tabindex="-1"

        id="quizFeedback">

        <strong>

          ${

            a.correct

              ? '✓ Correct!'

              : 'Not quite.'

          }

        </strong>

        ${esc(q.f)}

      </div>

      <div class="actions">

        <button

          class="primary"

          id="nextQuestion">

          ${

            s.i === total - 1

              ? 'See results'

              : 'Next question →'

          }

        </button>

      </div>

    `;

  } else {

    html += `

      <div

        id="validation"

        aria-live="polite"

        class="muted">

      </div>

    `;

  }

  $('stage').innerHTML =
    html + '</div>';

  $('stage')
    .querySelector('[data-full-text]')
    .onclick = openText;

  /* Submit answer */

  function answer(value) {

    if (s.answers[s.i]) {

      return;

    }

    s.answers[s.i] = {

      answer: value,

      correct: isCorrect(q, value)

    };

    if (s.answers.length === total) {

      done(stageIndex);

      if (key === 'check') {

        saveCheckResult();

      }

    }

    renderQuiz(

      key,

      questions,

      stageIndex

    );

    $('quizFeedback')?.focus();

  }

  /* Multiple choice event handlers */

  $('stage')
    .querySelectorAll('[data-answer]')
    .forEach(b => {

      b.onclick = () =>

        answer(

          Number(b.dataset.answer)

        );

    });

  /* Matching question event handler */

  if ($('submitMatch')) {

    $('submitMatch').onclick = () => {

      const vals = [

        ...$('stage')
          .querySelectorAll('[data-match]')

      ].map(x => x.value);

      if (vals.some(x => x === '')) {

        $('validation').textContent =

          'Choose an answer for every country.';

        return;

      }

      answer(vals.map(Number));

    };

  }

  /* Selection question event handler */

  if ($('submitSelect')) {

    $('submitSelect').onclick = () => {

      const v = $('shortSelect').value;

      if (v === '') {

        $('validation').textContent =

          'Choose an answer first.';

        return;

      }

      answer(Number(v));

    };

  }

  /* Next question */

  if ($('nextQuestion')) {

    $('nextQuestion').onclick = () => {

      s.i++;

      renderQuiz(

        key,

        questions,

        stageIndex

      );

      $('questionHeading')?.focus();

    };

  }

}

/* =========================================
   STAGE 6: FIND THE GRAMMAR!
========================================= */

function grammarPassage() {

  const tokens = [

    ...GRAMMAR.map(g => g.target),

    ...DISTRACTORS

  ].sort((a, b) => b.length - a.length);

  const re = new RegExp(

    tokens.map(

      x => x.replace(

        /[.*+?^${}()|[\]\\]/g,

        '\\$&'

      )

    ).join('|'),

    'g'

  );

  return PASSAGE.map(p => {

    let at = 0;

    let html = '';

    for (const m of p.matchAll(re)) {

      const t = m[0];

      html +=

        esc(p.slice(at, m.index))

        +

        `

        <button

          class="grammar-token ${

            state.found.has(t)

              ? 'found'

              : ''

          }"

          data-token="${esc(t)}">

          ${esc(t)}

        </button>

        `;

      at = m.index + t.length;

    }

    return `

      <p>

        ${html + esc(p.slice(at))}

      </p>

    `;

  }).join('');

}

function renderGrammar() {

  const i = state.grammar;

  let html = titleHTML(

    'Find the Grammar!',

    'Learning Focus 1 → Learning Focus 2. Find the highlighted text choices that match each grammar clue.'

  );

  html += `

    <div class="progress-row">

      <span>

        ${state.found.size} of
        ${GRAMMAR.length} expressions found

      </span>

    </div>

    <progress

      max="${GRAMMAR.length}"

      value="${state.found.size}"

      aria-label="Grammar progress">

    </progress>

  `;

  /* Grammar completion screen */

  if (i >= GRAMMAR.length) {

    $('stage').innerHTML =

      html

      +

      `

      <div class="score">

        <h3>

          Grammar mission complete!

        </h3>

        <strong>

          ${GRAMMAR.length}/${GRAMMAR.length}

        </strong>

        <p>

          You found Why, Because, a date,

          and an ordinal number

          in the original story.

        </p>

      </div>

      <button id="retryGrammar">

        ↻ Try again

      </button>

      <article

        class="passage"

        style="margin-top:16px">

        ${passageHTML()}

      </article>

      `;

    $('retryGrammar').onclick = () => {

      state.grammar = 0;

      state.found.clear();

      state.done.delete(5);

      render();

    };

    return;

  }

  /* Current grammar clue */

  const q = GRAMMAR[i];

  html += `

    <div class="question">

      <h3>

        ${i + 1}. ${esc(q.q)}

      </h3>

      <div

        id="grammarFeedback"

        class="feedback neutral"

        aria-live="polite">

        Select an expression in the passage.

      </div>

      <div class="actions">

        <button

          id="nextGrammar"

          class="primary"

          hidden>

          Next clue →

        </button>

      </div>

    </div>

    <article class="passage">

      ${grammarPassage()}

    </article>

  `;

  $('stage').innerHTML = html;

  const fb = $('grammarFeedback');

  const next = $('nextGrammar');

  function success() {

    fb.className = 'feedback good';

    fb.textContent = '✓ ' + q.f;

    next.hidden = false;

    next.textContent =

      i === GRAMMAR.length - 1

        ? 'See results'

        : 'Next clue →';

    $('stage')
      .querySelectorAll('[data-token]')
      .forEach(b => {

        b.classList.toggle(

          'found',

          state.found.has(b.dataset.token)

        );

        b.classList.remove('wrong');

        b.disabled = true;

      });

    if (state.found.size === GRAMMAR.length) {

      done(5);

    }

  }

  $('stage')
    .querySelectorAll('[data-token]')
    .forEach(b => {

      b.onclick = () => {

        if (b.dataset.token === q.target) {

          state.found.add(q.target);

          success();

        } else {

          b.classList.add('wrong');

          fb.className = 'feedback bad';

          fb.textContent =

            'Not quite. Read the clue and try another expression.';

        }

      };

    });

  next.onclick = () => {

    state.grammar++;

    renderGrammar();

    $('stage')
      .querySelector('[data-full-text]')
      .onclick = openText;

  };

  if (state.found.has(q.target)) {

    success();

  }

}

/* =========================================
   STAGE 7: DESTINATIONS
========================================= */

function mapMarkup() {

  return `

    <svg

      id="worldMap"

      viewBox="0 0 900 365"

      role="group"

      aria-label="Interactive world map with five country markers">

      <rect

        x="0"

        y="0"

        width="900"

        height="365"

        fill="#e7f4ff"/>

      <path

        d="${LAND}"

        fill="#b9d8c8"

        stroke="#87b6a1"

        stroke-width="1.2"

        stroke-linejoin="round"/>

      ${COUNTRIES.map(c => `

        <g

          class="marker"

          data-country="${c.id}"

          tabindex="0"

          role="button"

          aria-label="Explore ${c.name}"

          aria-pressed="false"

          transform="translate(${c.x} ${c.y})">

          <circle r="8"/>

          <text

            x="${c.dx}"

            y="${c.dy}"

            text-anchor="${c.anchor}">

            ${c.name}

          </text>

        </g>

      `).join('')}

    </svg>

  `;

}

function renderMap() {

  $('stage').innerHTML =

    titleHTML(

      'Destinations',

      'Visit the five countries from the story. Select a country to discover its tradition and hear its birthday greeting.'

    )

    +

    `

    <div id="mapWorkspace">

      <div class="stage-head">

        <h3>

          World birthday map

        </h3>

        <button

          id="fullMapBtn"

          class="accent">

          ⛶ Full Map

        </button>

      </div>

      <div class="progress-row">

        <span id="visitedCount"></span>

      </div>

      <progress

        id="mapProgress"

        max="5"

        value="${state.visited.size}"

        aria-label="Countries visited">

      </progress>

      <div class="toolbar">

        <button

          id="zoomIn"

          aria-label="Zoom in">

          ＋

        </button>

        <button

          id="zoomOut"

          aria-label="Zoom out">

          −

        </button>

        <button id="resetMap">

          Reset map

        </button>

        <small>

          Zoom in and drag the map to move around.

        </small>

      </div>

      <div class="map-layout">

        <div>

          <div class="map-frame">

            ${mapMarkup()}

          </div>

          <div

            class="map-picks"

            aria-label="Select a country">

            ${COUNTRIES.map(c => `

              <button data-pick="${c.id}">

                ${c.name}

              </button>

            `).join('')}

          </div>

          <small>

            Map: simplified Natural Earth land outline;

            markers show approximate country locations.

          </small>

        </div>

        <aside

          class="country-panel"

          id="countryPanel"

          aria-live="polite">

        </aside>

      </div>

    </div>

    `;

  const svg = $('worldMap');

  /* Full Map button */

  $('fullMapBtn').onclick = () =>

    setFullMap(!state.mapFull);

  /* Zoom buttons */

  $('zoomIn').onclick = () =>

    zoomMap(1.5);

  $('zoomOut').onclick = () =>

    zoomMap(1 / 1.5);

  /* Reset map */

  $('resetMap').onclick = () => {

    state.view = {

      x: 0,

      y: 0,

      w: 900,

      h: 365

    };

    applyView();

  };

  /* Country selection buttons */

  $('stage')
    .querySelectorAll('[data-pick]')
    .forEach(b => {

      b.onclick = () =>

        pickCountry(b.dataset.pick);

    });

  /* Interactive map markers */

  svg
    .querySelectorAll('[data-country]')
    .forEach(g => {

      g.onclick = () =>

        pickCountry(g.dataset.country);

      g.onkeydown = e => {

        if (

          e.key === 'Enter' ||

          e.key === ' '

        ) {

          e.preventDefault();

          pickCountry(g.dataset.country);

        }

      };

    });

  /* Map dragging */

  let drag = null;

  svg.addEventListener(

    'pointerdown',

    e => {

      if (

        e.target.closest('[data-country]')

        ||

        state.view.w >= 900

      ) {

        return;

      }

      const m = svg.getScreenCTM();

      if (!m) {

        return;

      }

      drag = {

        id: e.pointerId,

        x: e.clientX,

        y: e.clientY,

        vx: state.view.x,

        vy: state.view.y,

        sx: m.a,

        sy: m.d

      };

      svg.setPointerCapture(e.pointerId);

      svg.classList.add('dragging');

    }

  );

  svg.addEventListener(

    'pointermove',

    e => {

      if (

        !drag ||

        drag.id !== e.pointerId

      ) {

        return;

      }

      state.view.x =

        drag.vx -

        (e.clientX - drag.x) / drag.sx;

      state.view.y =

        drag.vy -

        (e.clientY - drag.y) / drag.sy;

      applyView();

    }

  );

  [

    'pointerup',

    'pointercancel',

    'lostpointercapture'

  ].forEach(event => {

    svg.addEventListener(

      event,

      () => {

        drag = null;

        svg.classList.remove('dragging');

      }

    );

  });

  applyView();

  updateCountry();

  if (state.mapFull) {

    setFullMap(true);

  }

}

/* =========================================
   MAP ZOOM AND PANNING
========================================= */

function applyView() {

  const v = state.view;

  v.x = Math.max(

    0,

    Math.min(900 - v.w, v.x)

  );

  v.y = Math.max(

    0,

    Math.min(365 - v.h, v.y)

  );

  $('worldMap')?.setAttribute(

    'viewBox',

    `${v.x} ${v.y} ${v.w} ${v.h}`

  );

  if ($('zoomIn')) {

    $('zoomIn').disabled =

      v.w <= 180.01;

  }

  if ($('zoomOut')) {

    $('zoomOut').disabled =

      v.w >= 899.99;

  }

}

function zoomMap(factor) {

  const v = state.view;

  const cx = v.x + v.w / 2;

  const cy = v.y + v.h / 2;

  v.w = Math.max(

    180,

    Math.min(900, v.w / factor)

  );

  v.h = v.w * 365 / 900;

  v.x = cx - v.w / 2;

  v.y = cy - v.h / 2;

  applyView();

}

/* =========================================
   COUNTRY SELECTION
========================================= */

function pickCountry(id) {

  stopSpeech();

  state.country = id;

  state.visited.add(id);

  if (

    state.visited.size ===

    COUNTRIES.length

  ) {

    done(6);

  }

  updateCountry();

}

/* =========================================
   COUNTRY INFORMATION AND FLAGS
========================================= */

function updateCountry() {

  $('visitedCount').textContent =

    `${state.visited.size} / 5 countries visited`;

  $('mapProgress').value =

    state.visited.size;

  const c = COUNTRIES.find(

    x => x.id === state.country

  );

  /* Highlight the selected map marker */

  $('worldMap')
    .querySelectorAll('[data-country]')
    .forEach(g => {

      const selected =

        g.dataset.country ===

        state.country;

      g.classList.toggle(

        'active',

        selected

      );

      g.setAttribute(

        'aria-pressed',

        selected

      );

    });

  /* Update destination buttons */

  $('stage')
    .querySelectorAll('[data-pick]')
    .forEach(b => {

      b.classList.toggle(

        'selected',

        b.dataset.pick === state.country

      );

      b.textContent =

        COUNTRIES.find(

          x => x.id === b.dataset.pick

        ).name

        +

        (

          state.visited.has(b.dataset.pick)

            ? ' ✓'

            : ''

        );

      b.setAttribute(

        'aria-pressed',

        b.dataset.pick === state.country

      );

    });

  /* Default destination panel */

  if (!c) {

    $('countryPanel').innerHTML = `

      <h3>

        Choose a destination

      </h3>

      <p>

        Select a map marker or a country button.

      </p>

    `;

    return;

  }

  /* Selected destination information */

  $('countryPanel').innerHTML = `

    <div class="country-heading">

      <img

        class="country-flag"

        src="${FLAGS[c.id]}"

        alt="Flag of ${esc(c.name)}">

      <h3>

        ${esc(c.name)}

      </h3>

    </div>

    <p class="eyebrow">

      From the reading passage

    </p>

    <p>

      ${esc(c.tradition)}

    </p>

    <p class="muted">

      Text connection: ${esc(c.evidence)}

    </p>

    <div class="culture">

      <div class="eyebrow">

        Cultural extension · ${esc(c.language)}

      </div>

      <p

        class="greeting"

        lang="${c.lang}">

        ${esc(c.greeting)}

      </p>

      <p class="muted">

        Happy Birthday!

      </p>

      <div class="actions">

        <button

          class="primary"

          id="greetingAudio">

          ▶ Hear greeting

        </button>

        <button

          data-stop

          disabled>

          ■ Stop

        </button>

      </div>

      <small

        data-speech-status

        aria-live="polite">

        Audio uses your device’s language voices.

      </small>

    </div>

  `;

  /* Local-language greeting playback */

  $('greetingAudio').onclick = () =>

    speak(

      [c.greeting],

      c.lang,

      .85

    );

  bindAudio($('countryPanel'));

}

/* =========================================
   FULL MAP MODE
========================================= */

function setFullMap(on) {

  state.mapFull = on;

  $('mapWorkspace')?.classList.toggle(

    'fullmap',

    on

  );

  if ($('fullMapBtn')) {

    $('fullMapBtn').textContent =

      on

        ? '✕ Exit Full Map'

        : '⛶ Full Map';

    $('fullMapBtn').focus();

  }

}

/* =========================================
   INITIALIZE APPLICATION
========================================= */

render();

</script>

</body>
</html>
