OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"
MODEL = "llama3.1:8b"
REQUEST_TIMEOUT = 300
NUM_PREDICT = 768

BLOOMS_LEVELS = {
    "Remember": "recall facts and basic concepts (define, list, recall, identify)",
    "Understand": "explain ideas or concepts (describe, explain, summarize, classify)",
    "Apply": "use information in new situations (solve, demonstrate, use, execute)",
    "Analyze": "draw connections among ideas (differentiate, organize, compare, examine)",
    "Evaluate": "justify a decision or course of action (argue, defend, judge, critique)",
    "Create": "produce new or original work (design, construct, develop, formulate)",
}

SECTION_LABELS = {
    "course_objectives": "Course Objectives",
    "course_outcomes": "Course Outcomes",
    "program_objectives": "Program Objectives",
    "program_outcomes": "Program Outcomes",
    "syllabus": "Unit-wise Syllabus",
    "books": "Textbooks and References",
    "youtube": "YouTube Suggestions",
}

PROGRAM_LEVELS = {
    "1": "Diploma",
    "2": "Undergraduate (B.Tech/B.E.)",
    "3": "Undergraduate (B.Sc.)",
    "4": "Undergraduate (BCA/BCS)",
    "5": "Undergraduate (B.Com/BBA)",
    "6": "Postgraduate (M.Tech/M.E.)",
    "7": "Postgraduate (M.Sc.)",
    "8": "Postgraduate (MCA/MBA)",
    "9": "PhD / Doctoral",
    "10": "Other (Custom)",
}
