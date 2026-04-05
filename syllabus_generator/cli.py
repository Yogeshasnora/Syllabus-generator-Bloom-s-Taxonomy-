import re
import sys

from syllabus_generator.config import PROGRAM_LEVELS, SECTION_LABELS
from syllabus_generator.display import display_header, display_results, display_section, print_rule, save_to_file
from syllabus_generator.generators import (
    generate_course_objectives,
    generate_course_outcomes,
    generate_program_objectives,
    generate_program_outcomes,
    generate_syllabus,
    generate_textbooks,
    generate_youtube_suggestions,
)
from syllabus_generator.ollama_client import check_ollama_connection


def get_user_input() -> dict:
    print()
    print_rule("=", 60)
    print("SYLLABUS GENERATOR - Powered by llama3.1:8b")
    print_rule("=", 60)

    print("\nSelect Academic Level:")
    for key, value in PROGRAM_LEVELS.items():
        print(f"{key}. {value}")

    while True:
        choice = input("\nEnter choice (1-10): ").strip()
        if choice in PROGRAM_LEVELS:
            level = PROGRAM_LEVELS[choice]
            if choice == "10":
                level = input("Enter custom level: ").strip()
            break
        print("Invalid choice. Try again.")

    program = input("\nEnter Program Name (for example, B.Tech Computer Science): ").strip()
    if not program:
        program = f"{level} Program"

    course = input("Enter Course/Subject Name (for example, Data Structures): ").strip()
    if not course:
        course = "Core Subject"

    while True:
        try:
            num_units = int(input("Number of Units/Modules (1-10): ").strip())
            if 1 <= num_units <= 10:
                break
            print("Enter a number between 1 and 10.")
        except ValueError:
            print("Please enter a valid integer.")

    save = input("\nSave results to file after each generated section? (y/n): ").strip().lower() == "y"

    return {
        "level": level,
        "program": program,
        "course": course,
        "num_units": num_units,
        "save": save,
    }


def get_output_filename(program: str, course: str) -> str:
    safe_name = re.sub(r"[^\w\s-]", "", f"{course}_{program}").replace(" ", "_")
    return f"syllabus_{safe_name}.txt"


def build_generation_actions(program: str, course: str, level: str, num_units: int) -> dict:
    return {
        "course_objectives": lambda: generate_course_objectives(program, course, level),
        "course_outcomes": lambda: generate_course_outcomes(program, course, level),
        "program_objectives": lambda: generate_program_objectives(program, level),
        "program_outcomes": lambda: generate_program_outcomes(program, level),
        "syllabus": lambda: generate_syllabus(program, course, level, num_units),
        "books": lambda: generate_textbooks(program, course, level),
        "youtube": lambda: generate_youtube_suggestions(program, course, level),
    }


def print_menu(results: dict) -> None:
    print()
    print_rule("-", 60)
    print("Select a section to generate")
    print_rule("-", 60)
    for index, (key, label) in enumerate(SECTION_LABELS.items(), start=1):
        status = "done" if key in results else "pending"
        print(f"{index}. {label} [{status}]")
    print("8. Generate all remaining sections")
    print("9. Show generated sections so far")
    print("0. Exit")


def run() -> None:
    print("\nChecking Ollama connection...", end="", flush=True)
    if not check_ollama_connection():
        from syllabus_generator.config import MODEL
        print(f"\n\nWARNING: Could not verify '{MODEL}' in Ollama.")
        print("Ensure Ollama is running and the model is pulled:")
        print("  ollama serve")
        print(f"  ollama pull {MODEL}")
        continue_anyway = input("\nContinue anyway? (y/n): ").strip().lower()
        if continue_anyway != "y":
            sys.exit(0)
    else:
        print(" connected.")

    user_input = get_user_input()
    results = {
        "info": {
            "program": user_input["program"],
            "course": user_input["course"],
            "level": user_input["level"],
            "num_units": user_input["num_units"],
        }
    }

    actions = build_generation_actions(
        user_input["program"],
        user_input["course"],
        user_input["level"],
        user_input["num_units"],
    )
    output_filename = get_output_filename(user_input["program"], user_input["course"])

    while True:
        print_menu(results)
        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Exiting.")
            break

        if choice == "9":
            display_results(results)
            continue

        if choice == "8":
            pending_keys = [key for key in SECTION_LABELS if key not in results]
            if not pending_keys:
                print("All sections have already been generated.")
                continue
            for key in pending_keys:
                print(f"\nGenerating {SECTION_LABELS[key]}...", end="", flush=True)
                results[key] = actions[key]()
                print(" done")
                display_header(results["info"])
                display_section(key, results)
                if user_input["save"]:
                    save_to_file(results, output_filename)
            continue

        if choice in {str(index) for index in range(1, 8)}:
            section_key = list(SECTION_LABELS.keys())[int(choice) - 1]
            print(f"\nGenerating {SECTION_LABELS[section_key]}...", end="", flush=True)
            results[section_key] = actions[section_key]()
            print(" done")
            display_header(results["info"])
            display_section(section_key, results)
            if user_input["save"]:
                save_to_file(results, output_filename)
            continue

        print("Invalid choice. Try again.")
