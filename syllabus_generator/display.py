import io
from contextlib import redirect_stdout

from syllabus_generator.config import BLOOMS_LEVELS, SECTION_LABELS


def print_rule(char: str = "=", width: int = 72) -> None:
    print(char * width)


def print_header(title: str) -> None:
    print()
    print_rule("=")
    print(title)
    print_rule("=")


def print_section(title: str) -> None:
    print()
    print_rule("-", 60)
    print(title)
    print_rule("-", 60)


def display_header(info: dict) -> None:
    print_rule("#")
    print("AI SYLLABUS GENERATOR")
    print_rule("#")
    print(f"Program : {info['program']}")
    print(f"Course  : {info['course']}")
    print(f"Level   : {info['level']}")
    print(f"Units   : {info['num_units']}")


def display_section(section_key: str, results: dict) -> None:
    if section_key == "course_objectives":
        print_header("COURSE OBJECTIVES")
        items = results.get(section_key, [])
        if not items:
            print("No valid course objectives were returned.")
        for index, objective in enumerate(items, start=1):
            print(f"CO{index}. {objective}")

    elif section_key == "course_outcomes":
        print_header("COURSE OUTCOMES")
        items = results.get(section_key, [])
        if not items:
            print("No valid course outcomes were returned.")
        for outcome in items:
            print(f"- {outcome}")

    elif section_key == "program_objectives":
        print_header("PROGRAM OBJECTIVES")
        items = results.get(section_key, [])
        if not items:
            print("No valid program objectives were returned.")
        for index, objective in enumerate(items, start=1):
            print(f"PEO{index}. {objective}")

    elif section_key == "program_outcomes":
        print_header("PROGRAM OUTCOMES")
        items = results.get(section_key, [])
        if not items:
            print("No valid program outcomes were returned.")
        for outcome in items:
            print(f"- {outcome}")

    elif section_key == "syllabus":
        print_header("UNIT-WISE SYLLABUS")
        units = results.get(section_key, {}).get("units", [])
        if not units:
            print("No valid syllabus units were returned.")
        for unit in units:
            print_rule("-", 60)
            print(f"UNIT {unit.get('unit_number', '?')}: {unit.get('unit_title', '')}")
            print(f"Duration Hours : {unit.get('duration_hours', '?')}")
            print(f"Bloom Level    : {unit.get('bloom_level', '?')}")
            print("Topics:")
            for topic in unit.get("topics", []):
                print(f"- {topic}")
                for subtopic in unit.get("subtopics", {}).get(topic, []):
                    print(f"  * {subtopic}")
            print("Learning Outcomes:")
            for outcome in unit.get("learning_outcomes", []):
                print(f"- {outcome}")

    elif section_key == "books":
        books = results.get(section_key, {})
        print_header("TEXTBOOKS")
        textbooks = books.get("textbooks", [])
        reference_books = books.get("reference_books", [])
        if not textbooks and not reference_books:
            print("No valid book recommendations were returned.")
        for index, book in enumerate(textbooks, start=1):
            print(f"[{index}] {book.get('title', 'N/A')}")
            print(f"  Authors   : {book.get('authors', 'N/A')}")
            print(f"  Publisher : {book.get('publisher', 'N/A')}")
            print(f"  Year      : {book.get('year', 'N/A')}")
            print(f"  Edition   : {book.get('edition', 'N/A')}")
            print(f"  Reason    : {book.get('reason', 'N/A')}")
        print_section("REFERENCE BOOKS")
        for index, book in enumerate(reference_books, start=1):
            print(f"[{index}] {book.get('title', 'N/A')}")
            print(f"  Authors   : {book.get('authors', 'N/A')}")
            print(f"  Publisher : {book.get('publisher', 'N/A')}")
            print(f"  Year      : {book.get('year', 'N/A')}")
            print(f"  Edition   : {book.get('edition', 'N/A')}")
            print(f"  Reason    : {book.get('reason', 'N/A')}")

    elif section_key == "youtube":
        print_header("YOUTUBE SUGGESTIONS")
        items = results.get(section_key, [])
        if not items:
            print("No valid YouTube suggestions were returned.")
        for index, item in enumerate(items, start=1):
            print(f"[{index}] {item.get('channel_or_playlist', 'N/A')} ({item.get('type', 'Channel')})")
            print(f"  Bloom Level : {item.get('bloom_level', 'N/A')}")
            print(f"  Description : {item.get('description', 'N/A')}")
            print(f"  Search Query: {item.get('search_query', 'N/A')}")


def display_results(data: dict) -> None:
    display_header(data["info"])
    print_header("BLOOM'S TAXONOMY REFERENCE")
    for level_name, description in BLOOMS_LEVELS.items():
        print(f"- {level_name:<10} : {description}")
    for section_key in SECTION_LABELS:
        if section_key in data:
            display_section(section_key, data)
    print()
    print_rule("#")
    print("GENERATION COMPLETE")
    print_rule("#")


def save_to_file(data: dict, filename: str) -> None:
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        display_results(data)

    with open(filename, "w", encoding="utf-8") as file_handle:
        file_handle.write(buffer.getvalue())

    print(f"Output saved to: {filename}")
