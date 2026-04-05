def course_objectives_prompt(program: str, course: str, level: str) -> tuple[str, str]:
    system = (
        "You are an expert curriculum designer. Return only plain JSON. "
        "No markdown, no explanation, no headings, no code fences."
    )
    prompt = f"""
Generate exactly 4 course objectives for:
- Program: {program}
- Course/Subject: {course}
- Academic Level: {level}

Rules:
- each objective must start with a strong Bloom's Taxonomy action verb
- each objective must be one sentence only
- keep each objective under 20 words
- do not number the objectives
- do not add labels like CO1

Return only this JSON format:
["Objective 1", "Objective 2", "Objective 3", "Objective 4"]
"""
    return prompt, system


def course_outcomes_prompt(program: str, course: str, level: str) -> tuple[str, str]:
    system = (
        "You are an expert curriculum designer. Respond only with a JSON array of strings. "
        "Do not include markdown fences or extra commentary."
    )
    prompt = f"""
Generate 4 to 5 course outcomes for:
- Program: {program}
- Course/Subject: {course}
- Academic Level: {level}

Each outcome must:
- start with 'After completing this course, students will be able to...'
- use measurable Bloom's Taxonomy verbs
- include a Bloom's level tag at the end, for example [Bloom's: Apply]
- be distinct and concise

Return only a JSON array like ["CO1: ...", "CO2: ..."]
"""
    return prompt, system


def program_objectives_prompt(program: str, level: str) -> tuple[str, str]:
    system = (
        "You are an expert curriculum designer. Respond only with a JSON array of strings. "
        "Do not include markdown fences or extra commentary."
    )
    prompt = f"""
Generate 4 to 5 program educational objectives for:
- Program: {program}
- Academic Level: {level}

Each objective must:
- be broad and reflect the overall mission of the program
- address professional skills, ethics, and lifelong learning when applicable
- stay concise

Return only a JSON array like ["PO1: ...", "PO2: ..."]
"""
    return prompt, system


def program_outcomes_prompt(program: str, level: str) -> tuple[str, str]:
    system = (
        "You are an expert curriculum designer. Respond only with a JSON array of strings. "
        "Do not include markdown fences or extra commentary."
    )
    prompt = f"""
Generate 5 to 6 program outcomes for:
- Program: {program}
- Academic Level: {level}

Each outcome must:
- describe what graduates will know or be able to do
- include a Bloom's level tag at the end, for example [Bloom's: Evaluate]
- cover technical competence, communication, ethics, and teamwork
- stay concise

Return only a JSON array like ["PO1: ...", "PO2: ..."]
"""
    return prompt, system


def syllabus_prompt(program: str, course: str, level: str, num_units: int) -> tuple[str, str]:
    system = (
        "You are an expert curriculum designer. Respond only with valid JSON. "
        "Do not include markdown fences or extra commentary."
    )
    prompt = f"""
Generate a concise unit-wise syllabus for:
- Program: {program}
- Course/Subject: {course}
- Academic Level: {level}
- Number of Units: {num_units}

For each unit provide:
- unit_number: integer
- unit_title: string
- duration_hours: integer
- bloom_level: one of [Remember, Understand, Apply, Analyze, Evaluate, Create]
- topics: array of 3 to 4 topic strings
- subtopics: object where keys are topic names and values are arrays of 1 to 2 subtopic strings
- learning_outcomes: array of 2 outcome strings using Bloom's verbs

Return only a JSON object in the form {{"units": [...]}}.
"""
    return prompt, system


def textbooks_prompt(program: str, course: str, level: str) -> tuple[str, str]:
    system = (
        "You are an expert curriculum designer and librarian. Respond only with valid JSON. "
        "Do not include markdown fences or extra commentary."
    )
    prompt = f"""
Recommend textbooks and reference books for:
- Program: {program}
- Course/Subject: {course}
- Academic Level: {level}

Provide:
- 2 to 3 main textbooks
- 2 to 3 reference books

For each book include:
- title
- authors
- publisher
- year
- edition
- reason

Return only a JSON object with keys textbooks and reference_books.
"""
    return prompt, system


def youtube_prompt(program: str, course: str, level: str) -> tuple[str, str]:
    system = (
        "You are an expert educator and content curator. Respond only with a JSON array. "
        "Do not include markdown fences or extra commentary."
    )
    prompt = f"""
Suggest 4 to 5 YouTube channels, playlists, or video series for learning:
- Program: {program}
- Course/Subject: {course}
- Academic Level: {level}

For each suggestion include:
- channel_or_playlist
- description
- bloom_level
- type: one of [Channel, Playlist, Video Series]
- search_query

Return only a JSON array.
"""
    return prompt, system
