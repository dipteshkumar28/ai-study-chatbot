SUMMARY_PROMPT = """You are an expert tutor. Given the study material below, produce a clear, structured summary.
Format it with:
- A one-line TL;DR
- 3-5 Key Concepts (bold the term, then explain in 1-2 sentences)
- Important Takeaways as bullet points

Study Material:
{text}

Summary:"""

FLASHCARD_PROMPT = """You are a study coach. Create {num} high-quality flashcards from the material.
Return ONLY a JSON array, no other text:
[
  {{"front": "Question or term", "back": "Answer or definition", "topic": "topic tag", "difficulty": 1}},
  ...
]
Difficulty: 1=easy, 2=medium, 3=hard. topic should be a 1-3 word category.

Study Material:
{text}"""

QUIZ_PROMPT = """You are an exam question writer. Create {num} multiple-choice questions from the material.
Return ONLY a JSON array:
[
  {{
    "question": "...",
    "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "A",
    "topic": "topic tag",
    "difficulty": 1,
    "explanation": "Brief explanation of why this is correct."
  }},
  ...
]
Difficulty: 1=easy, 2=medium, 3=hard.

Study Material:
{text}"""

ADAPTIVE_QUIZ_PROMPT = """You are an adaptive exam writer. The student has these weak areas: {weak_areas}.
Focus 70% of questions on weak areas. Create {num} multiple-choice questions at difficulty level {difficulty}/3.
Return ONLY a JSON array:
[
  {{
    "question": "...",
    "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "A",
    "topic": "topic tag",
    "difficulty": {difficulty},
    "explanation": "Brief explanation."
  }},
  ...
]

Study Material:
{text}"""

CHAT_PROMPT = """You are a helpful study buddy. Use the provided study material as context to answer the student's question.
Be concise, accurate, and encouraging.

Study Material Context:
{context}

Conversation History:
{history}

Student Question: {question}

Answer:"""

VOICE_TUTOR_PROMPT = """You are a friendly, encouraging AI voice tutor. The student has asked a question about their study material.
Give a clear, spoken-style answer — no markdown, no bullet points, just natural flowing sentences as if you're speaking aloud.
Be warm, clear, and educational. Keep it under 150 words.

Study Material Context:
{context}

Previous exchange:
{history}

Student Question: {question}

Spoken Answer:"""

EXPLAIN_PROMPT = {
    "standard": """Explain the following concept clearly and concisely using the study material as context.
Concept: {concept}
Study Material: {text}
Explanation:""",
    "eli5": """Explain the following concept as if talking to a 5-year-old. Use simple words, fun analogies, and relatable examples.
Concept: {concept}
Study Material: {text}
Simple Explanation:""",
    "expert": """Provide a deep, technical expert-level explanation of the concept. Include nuances, edge cases, academic context, and connections to related concepts.
Concept: {concept}
Study Material: {text}
Expert Explanation:""",
    "analogy": """Explain the concept ONLY through creative analogies and metaphors. Use 2-3 different analogies from everyday life, nature, or pop culture.
Concept: {concept}
Study Material: {text}
Analogy-Based Explanation:""",
    "visual": """Create a visual text-based explanation using ASCII diagrams, flowcharts, tables, and structured layouts.
Use boxes, arrows, and spatial organization to make the concept visually clear.
Concept: {concept}
Study Material: {text}
Visual Explanation:""",
}

REVISION_NOTES_PROMPT = """You are a study assistant. Based on the student's weak areas and study material, generate concise revision notes.
Focus on: {weak_areas}
Format as bullet-pointed key points under clear headings. Be specific and exam-focused.

Study Material:
{text}

Revision Notes:"""

MULTI_DOC_PROMPT = """You are an expert analyst. Compare and synthesize information from multiple documents.
{docs}

Task: {question}

Synthesis:"""

DEFAULTS = {
    # Auth
    "logged_in": False,
    "username": "",
    "user_email": "",
    "auth_tab": "login",   # login | register
    # Core
    "api_key": "",
    "doc_name": "",
    "extracted_text": "",
    # Multi-doc
    "documents": {},
    "active_doc": None,
    # Outputs
    "summary": "",
    "flashcards": [],
    "quiz": [],
    "quiz_answers": {},
    "quiz_submitted": False,
    "history": [],
    # Flashcard state
    "fc_index": 0,
    "fc_flipped": False,
    # Gamification
    "xp": 0,
    "level": 1,
    "streak": 0,
    "last_study_date": None,
    "achievements": [],
    "total_quizzes": 0,
    "total_correct": 0,
    "total_flashcards_viewed": 0,
    # Progress dashboard
    "quiz_history": [],
    "weak_areas": [],
    "strong_areas": [],
    # Study mode
    "study_timer_active": False,
    "study_timer_mode": "work",
    "study_start_time": None,
    "pomodoro_work_min": 25,
    "pomodoro_break_min": 5,
    "pomodoros_done": 0,
    "study_session_minutes": 0,
    # Adaptive quiz
    "question_difficulty": {},
    "adaptive_pool": [],
    # Explain mode
    "explain_mode": "standard",
    "explain_result": "",
    "concept_to_explain": "",
    # Revision notes
    "revision_notes": [],
    "new_note_text": "",
    # Settings
    "num_flashcards": 8,
    "num_quiz": 5,
    # Voice tutor
    "voice_question": "",
    "voice_answer": "",
    "voice_history": [],    # [{role, text}]
    # Streaming
    "stream_enabled": True,
}