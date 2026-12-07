/* ===== Course registry =====
   To add a class or unit:
   1. Copy templates/unit-template.html into courses/<course-id>/<unit-id>.html
   2. Add an entry below. Leave out "path" (or set ready:false) to show it as "Coming soon".
   Paths are relative to the site root. */
window.SITE_COURSES = [
  {
    id: "ap-physics-1",
    name: "AP Physics 1",
    blurb: "Algebra-based mechanics: motion, forces, energy, momentum, rotation and fluids.",
    units: [
      { id: "workshop", name: "Workshop: 8 hands-on missions", path: "courses/ap-physics-1/workshop.html", ready: true, workshop: 8 },
      { id: "unit-1", name: "Unit 1: Kinematics", path: "courses/ap-physics-1/unit-1.html", ready: true, cls: "class-1.html" },
      { id: "unit-2", name: "Unit 2: Force and Translational Dynamics", path: "courses/ap-physics-1/unit-2.html", ready: true, cls: "class-2.html" },
      { id: "unit-3", name: "Unit 3: Work, Energy & Power (+ Momentum)", path: "courses/ap-physics-1/unit-3.html", ready: true, cls: "class-3.html" },
      { id: "unit-4", name: "Unit 4: Linear Momentum", path: "courses/ap-physics-1/unit-4.html", ready: true, cls: "class-3.html#mom-intro-c3" },
      { id: "unit-5", name: "Unit 5: Torque and Rotational Dynamics", path: "courses/ap-physics-1/unit-5.html", ready: true },
      { id: "unit-6", name: "Unit 6: Energy and Momentum of Rotating Systems" },
      { id: "unit-7", name: "Unit 7: Oscillations" },
      { id: "unit-8", name: "Unit 8: Fluids" }
    ],
    // the same course in the order of the user's own class ("My class" in the course menu)
    classUnits: [
      { id: "class-1", name: "Unit 1: Kinematics", path: "courses/ap-physics-1/class-1.html", ready: true, ap: "unit-1.html" },
      { id: "class-2", name: "Unit 2: Newton's Laws", path: "courses/ap-physics-1/class-2.html", ready: true, ap: "unit-2.html" },
      { id: "class-3", name: "Unit 3: Energy & Momentum", path: "courses/ap-physics-1/class-3.html", ready: true, ap: "unit-3.html" },
      { id: "class-4", name: "Unit 4: Circular Motion & Gravity", path: "courses/ap-physics-1/class-4.html", ready: true, ap: "unit-2.html#circular-ch-u2" },
      { id: "class-review", name: "Semester Review", path: "courses/ap-physics-1/class-review.html", ready: true }
    ]
  },
  {
    id: "ap-csa",
    name: "AP Computer Science A",
    blurb: "Java: objects and methods, selection and iteration, writing classes, and data collections.",
    units: [
      { id: "workshop", name: "Workshop: 7 hands-on missions", path: "courses/ap-csa/workshop.html", ready: true, workshop: 7 },
      { id: "unit-1", name: "Unit 1: Using Objects and Methods", path: "courses/ap-csa/unit-1.html", ready: true },
      { id: "unit-2", name: "Unit 2: Selection and Iteration", path: "courses/ap-csa/unit-2.html", ready: true },
      { id: "unit-3", name: "Unit 3: Class Creation", path: "courses/ap-csa/unit-3.html", ready: true, cls: "class-3.html" },
      { id: "unit-4", name: "Unit 4: Data Collections" }
    ],
    // the user's own class ("My class" in the course menu). Units 1 and 2 follow the AP order, so they link to the AP pages.
    classUnits: [
      { id: "class-1", name: "Unit 1: Using Objects and Methods", path: "courses/ap-csa/unit-1.html", ready: true },
      { id: "class-2", name: "Unit 2: Selection and Iteration", path: "courses/ap-csa/unit-2.html", ready: true },
      { id: "class-3", name: "Unit 3: Class Creation (review packet)", path: "courses/ap-csa/class-3.html", ready: true, ap: "unit-3.html" },
      { id: "class-4", name: "Unit 4: Data Collections" }
    ]
  },
  {
    id: "french-1",
    section: "languages",
    name: "French",
    blurb: "From your first bonjour to college-level grammar: the basics, then the subjunctive, si clauses and essay writing.",
    units: [
      { id: "workshop", group: "Workshop", name: "Workshop: 9 hands-on missions", path: "courses/french-1/workshop.html", ready: true, workshop: 9 },
      { id: "unit-1", group: "Level 1 · The basics", name: "Unit 1: Bonjour ! The basics", path: "courses/french-1/unit-1.html", ready: true },
      { id: "unit-2", group: "Level 1 · The basics", name: "Unit 2: People and things", path: "courses/french-1/unit-2.html", ready: true },
      { id: "unit-3", group: "Level 1 · The basics", name: "Unit 3: Verbs in the present", path: "courses/french-1/unit-3.html", ready: true },
      { id: "unit-4", group: "Level 1 · The basics", name: "Unit 4: Everyday life", path: "courses/french-1/unit-4.html", ready: true },
      { id: "unit-5", group: "Level 1 · The basics", name: "Unit 5: Past and future", path: "courses/french-1/unit-5.html", ready: true },
      { id: "unit-6", group: "Level 1 · The basics", name: "Unit 6: At home", path: "courses/french-1/unit-6.html", ready: true },
      { id: "unit-7", group: "Level 1 · The basics", name: "Unit 7: Clothes and shopping", path: "courses/french-1/unit-7.html", ready: true },
      { id: "unit-8", group: "Level 1 · The basics", name: "Unit 8: Travel", path: "courses/french-1/unit-8.html", ready: true },
      { id: "vocab", group: "Level 1 · The basics", name: "Word bank: 1,000 common words", path: "courses/french-1/vocab.html", ready: true },
      { id: "college-1", group: "Level 2 · College French", name: "Unit 1: Le passé", path: "courses/french-1/college-1.html", ready: true },
      { id: "college-2", group: "Level 2 · College French", name: "Unit 2: Les pronoms", path: "courses/french-1/college-2.html", ready: true },
      { id: "college-3", group: "Level 2 · College French", name: "Unit 3: Futur et conditionnel", path: "courses/french-1/college-3.html", ready: true },
      { id: "college-4", group: "Level 2 · College French", name: "Unit 4: Le subjonctif", path: "courses/french-1/college-4.html", ready: true },
      { id: "college-5", group: "Level 2 · College French", name: "Unit 5: Le style", path: "courses/french-1/college-5.html", ready: true }
    ]
  },
  {
    id: "math",
    name: "Math",
    blurb: "The algebra you need first, then AP Precalculus: polynomials, exponentials and logs, trig and polar. Plus Math 3C in your class's order.",
    viewNames: ["AP Precalc", "My class"],
    // Math 3C, in the order of the user's class ("My class" in the course menu)
    classUnits: [
      { id: "m3c-1", name: "Math 3C Unit 1: Quadratics", path: "courses/math/m3c-1.html", ready: true },
      { id: "m3c-2", name: "Math 3C Unit 2: Circles", path: "courses/math/m3c-2.html", ready: true },
      { id: "m3c-3a", name: "Math 3C Unit 3A: Polygons & Area", path: "courses/math/m3c-3a.html", ready: true },
      { id: "m3c-3b", name: "Math 3C Unit 3B: 3D Figures", path: "courses/math/m3c-3b.html", ready: true },
      { id: "m3c-4", name: "Math 3C Unit 4: Solving Triangles", path: "courses/math/m3c-4.html", ready: true },
      { id: "m3c-review", name: "Math 3C Cumulative Review (12/16)", path: "courses/math/m3c-review.html", ready: true }
    ],
    units: [
      { id: "workshop", group: "Workshop", name: "Workshop: 8 hands-on missions", path: "courses/math/workshop.html", ready: true, workshop: 8 },
      { id: "pre-1", group: "Before Precalc · What to know first", name: "Unit 1: Algebra toolkit", path: "courses/math/pre-1.html", ready: true },
      { id: "pre-2", group: "Before Precalc · What to know first", name: "Unit 2: Linear equations and lines", path: "courses/math/pre-2.html", ready: true },
      { id: "pre-3", group: "Before Precalc · What to know first", name: "Unit 3: Quadratics", path: "courses/math/pre-3.html", ready: true },
      { id: "pre-4", group: "Before Precalc · What to know first", name: "Unit 4: Functions", path: "courses/math/pre-4.html", ready: true },
      { id: "pre-5", group: "Before Precalc · What to know first", name: "Unit 5: Geometry and right-triangle trig", path: "courses/math/pre-5.html", ready: true },
      { id: "precalc-1", group: "AP Precalculus", name: "Unit 1: Polynomial and Rational Functions", path: "courses/math/precalc-1.html", ready: true },
      { id: "precalc-2", group: "AP Precalculus", name: "Unit 2: Exponential and Logarithmic Functions", path: "courses/math/precalc-2.html", ready: true },
      { id: "precalc-3", group: "AP Precalculus", name: "Unit 3: Trigonometric and Polar Functions", path: "courses/math/precalc-3.html", ready: true },
      { id: "precalc-4", group: "AP Precalculus", name: "Unit 4: Functions with Parameters, Vectors and Matrices" }
    ]
  },
  {
    id: "comp-eng",
    name: "Intro to Computer Engineering",
    blurb: "Circuits and transistors, binary, logic gates, adders, flip-flops, state machines, processors and memory.",
    units: [
      { id: "workshop", name: "Workshop: 11 hands-on missions", path: "courses/comp-eng/workshop.html", ready: true, workshop: 11 },
      { id: "ce-1", name: "Unit 1: Circuits and Transistors", path: "courses/comp-eng/ce-1.html", ready: true },
      { id: "ce-2", name: "Unit 2: Number Systems and Data", path: "courses/comp-eng/ce-2.html", ready: true },
      { id: "ce-3", name: "Unit 3: Boolean Logic and Gates", path: "courses/comp-eng/ce-3.html", ready: true },
      { id: "ce-4", name: "Unit 4: Combinational Circuits", path: "courses/comp-eng/ce-4.html", ready: true },
      { id: "ce-5", name: "Unit 5: Sequential Logic and State Machines", path: "courses/comp-eng/ce-5.html", ready: true },
      { id: "ce-6", name: "Unit 6: Processors and Memory", path: "courses/comp-eng/ce-6.html", ready: true }
    ]
  },
  {
    id: "ml",
    name: "Machine Learning",
    blurb: "Data and models, regression, classification, generalization, neural networks, clustering and transformers.",
    units: [
      { id: "workshop", name: "Workshop: 11 hands-on missions", path: "courses/ml/workshop.html", ready: true, workshop: 11 },
      { id: "ml-1", name: "Unit 1: Foundations and Data", path: "courses/ml/ml-1.html", ready: true },
      { id: "ml-2", name: "Unit 2: Linear Regression and Gradient Descent", path: "courses/ml/ml-2.html", ready: true },
      { id: "ml-3", name: "Unit 3: Classification", path: "courses/ml/ml-3.html", ready: true },
      { id: "ml-4", name: "Unit 4: Generalization", path: "courses/ml/ml-4.html", ready: true },
      { id: "ml-5", name: "Unit 5: Neural Networks", path: "courses/ml/ml-5.html", ready: true },
      { id: "ml-6", name: "Unit 6: Unsupervised Learning and Modern AI", path: "courses/ml/ml-6.html", ready: true }
    ]
  },
  {
    id: "sat",
    name: "SAT",
    blurb: "The digital SAT: strategy, Reading and Writing, Math, and a full-length practice test.",
    units: [
      { id: "workshop", name: "Workshop: 5 hands-on missions", path: "courses/sat/workshop.html", ready: true, workshop: 5 },
      { id: "sat-1", name: "Format and strategy", path: "courses/sat/sat-1.html", ready: true },
      { id: "sat-tactics", name: "Strategy playbook", path: "courses/sat/sat-tactics.html", ready: true },
      { id: "sat-desmos", name: "Desmos and regression tactics", path: "courses/sat/sat-desmos.html", ready: true },
      { id: "sat-hardest", name: "The hardest questions, dissected", path: "courses/sat/sat-hardest.html", ready: true },
      { id: "sat-2", name: "Reading: ideas, evidence and craft", path: "courses/sat/sat-2.html", ready: true },
      { id: "sat-3", name: "Writing: grammar and expression", path: "courses/sat/sat-3.html", ready: true },
      { id: "sat-4", name: "Math: algebra", path: "courses/sat/sat-4.html", ready: true },
      { id: "sat-5", name: "Math: advanced math", path: "courses/sat/sat-5.html", ready: true },
      { id: "sat-6", name: "Math: data, geometry and trig", path: "courses/sat/sat-6.html", ready: true },
      { id: "sat-test", name: "Full-length practice test", path: "courses/sat/sat-test.html", ready: true }
    ]
  },
  {
    id: "act",
    name: "ACT",
    blurb: "The enhanced ACT: English, Math, Reading, optional Science and Writing, and a practice test.",
    units: [
      { id: "workshop", name: "Workshop: 4 hands-on missions", path: "courses/act/workshop.html", ready: true, workshop: 4 },
      { id: "act-1", name: "Format and strategy", path: "courses/act/act-1.html", ready: true },
      { id: "act-tactics", name: "Strategy playbook", path: "courses/act/act-tactics.html", ready: true },
      { id: "act-calc", name: "Calculator tactics: Desmos and TI-84", path: "courses/act/act-calc.html", ready: true },
      { id: "act-2", name: "English", path: "courses/act/act-2.html", ready: true },
      { id: "act-3", name: "Math: numbers, algebra and functions", path: "courses/act/act-3.html", ready: true },
      { id: "act-4", name: "Math: geometry, trig and statistics", path: "courses/act/act-4.html", ready: true },
      { id: "act-5", name: "Reading", path: "courses/act/act-5.html", ready: true },
      { id: "act-6", name: "Science (optional)", path: "courses/act/act-6.html", ready: true },
      { id: "act-7", name: "Writing (optional essay)", path: "courses/act/act-7.html", ready: true },
      { id: "act-test", name: "Half-length practice test", path: "courses/act/act-test.html", ready: true }
    ]
  },
  {
    id: "japanese",
    section: "languages",
    name: "Japanese",
    blurb: "From kana to JLPT N3, the way people really talk: konbini, trains, friends, part-time jobs, slang and Kansai-ben.",
    units: [
      { id: "anki", group: "Flashcards", name: "Anki: every word, kanji and phrase", path: "languages/anki.html", ready: true },
      { id: "ja-0", group: "Start here", name: "Unit 0: Sounds and kana", path: "courses/japanese/ja-0.html", ready: true },
      { id: "ja-1", group: "JLPT N5", name: "Unit 1: Meeting people", path: "courses/japanese/ja-1.html", ready: true },
      { id: "ja-2", group: "JLPT N5", name: "Unit 2: At the konbini", path: "courses/japanese/ja-2.html", ready: true },
      { id: "ja-3", group: "JLPT N5", name: "Unit 3: Eating out", path: "courses/japanese/ja-3.html", ready: true },
      { id: "ja-4", group: "JLPT N5", name: "Unit 4: Getting around", path: "courses/japanese/ja-4.html", ready: true },
      { id: "ja-5", group: "JLPT N5", name: "Unit 5: Making plans (casual speech)", path: "courses/japanese/ja-5.html", ready: true },
      { id: "ja-6", group: "JLPT N4", name: "Unit 6: Daily life and the te-form", path: "courses/japanese/ja-6.html", ready: true },
      { id: "ja-7", group: "JLPT N4", name: "Unit 7: Stories, experiences, opinions", path: "courses/japanese/ja-7.html", ready: true },
      { id: "ja-8", group: "JLPT N4", name: "Unit 8: Comparing and guessing", path: "courses/japanese/ja-8.html", ready: true },
      { id: "ja-9", group: "JLPT N4", name: "Unit 9: Favors, ability and “if”", path: "courses/japanese/ja-9.html", ready: true },
      { id: "ja-10", group: "JLPT N3", name: "Unit 10: Part-time job keigo", path: "courses/japanese/ja-10.html", ready: true },
      { id: "ja-11", group: "JLPT N3", name: "Unit 11: Feelings, passive, causative", path: "courses/japanese/ja-11.html", ready: true },
      { id: "ja-12", group: "JLPT N3", name: "Unit 12: Slang and Kansai-ben", path: "courses/japanese/ja-12.html", ready: true },
      { id: "ja-13", group: "JLPT N3", name: "Unit 13: The N3 toolkit", path: "courses/japanese/ja-13.html", ready: true }
    ]
  },
  {
    id: "chinese",
    section: "languages",
    name: "Mandarin (Taiwan)",
    blurb: "Traditional characters, zhuyin and Taiwan-style Mandarin, Novice to TOCFL B1: 7-Eleven, night markets, the MRT, LINE and real slang.",
    units: [
      { id: "anki", group: "Flashcards", name: "Anki: every word, kanji and phrase", path: "languages/anki.html", ready: true },
      { id: "zh-0", group: "Start here", name: "Unit 0: Tones and zhuyin", path: "courses/chinese/zh-0.html", ready: true },
      { id: "zh-1", group: "TOCFL Novice–A1", name: "Unit 1: First words", path: "courses/chinese/zh-1.html", ready: true },
      { id: "zh-2", group: "TOCFL Novice–A1", name: "Unit 2: 7-Eleven and money", path: "courses/chinese/zh-2.html", ready: true },
      { id: "zh-3", group: "TOCFL Novice–A1", name: "Unit 3: The night market", path: "courses/chinese/zh-3.html", ready: true },
      { id: "zh-4", group: "TOCFL Novice–A1", name: "Unit 4: MRT and getting around", path: "courses/chinese/zh-4.html", ready: true },
      { id: "zh-5", group: "TOCFL Novice–A1", name: "Unit 5: Plans and LINE", path: "courses/chinese/zh-5.html", ready: true },
      { id: "zh-6", group: "TOCFL A2", name: "Unit 6: Daily routine and time", path: "courses/chinese/zh-6.html", ready: true },
      { id: "zh-7", group: "TOCFL A2", name: "Unit 7: Describing and comparing", path: "courses/chinese/zh-7.html", ready: true },
      { id: "zh-8", group: "TOCFL A2", name: "Unit 8: Shopping and deals", path: "courses/chinese/zh-8.html", ready: true },
      { id: "zh-9", group: "TOCFL A2", name: "Unit 9: At the clinic (把 and 被)", path: "courses/chinese/zh-9.html", ready: true },
      { id: "zh-10", group: "TOCFL B1", name: "Unit 10: Work, school, polite speech", path: "courses/chinese/zh-10.html", ready: true },
      { id: "zh-11", group: "TOCFL B1", name: "Unit 11: Sound Taiwanese", path: "courses/chinese/zh-11.html", ready: true },
      { id: "zh-12", group: "TOCFL B1", name: "Unit 12: The B1 toolkit", path: "courses/chinese/zh-12.html", ready: true }
    ]
  }
  // Example for later:
  // { id: "ap-chemistry", name: "AP Chemistry", blurb: "...", units: [ { id: "unit-1", name: "Unit 1: Atomic Structure" } ] }
];
