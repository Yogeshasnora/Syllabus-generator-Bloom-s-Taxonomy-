from syllabus_generator.ollama_client import query_ollama
from syllabus_generator.parsers import parse_json_array, parse_json_list_of_objects, parse_json_object
from syllabus_generator.prompts import (
    course_objectives_prompt,
    course_outcomes_prompt,
    program_objectives_prompt,
    program_outcomes_prompt,
    syllabus_prompt,
    textbooks_prompt,
    youtube_prompt,
)


def generate_course_objectives(program: str, course: str, level: str) -> list[str]:
    prompt, system = course_objectives_prompt(program, course, level)
    return parse_json_array(query_ollama(prompt, system), limit=5)


def generate_course_outcomes(program: str, course: str, level: str) -> list[str]:
    prompt, system = course_outcomes_prompt(program, course, level)
    return parse_json_array(query_ollama(prompt, system), limit=5)


def generate_program_objectives(program: str, level: str) -> list[str]:
    prompt, system = program_objectives_prompt(program, level)
    return parse_json_array(query_ollama(prompt, system), limit=5)


def generate_program_outcomes(program: str, level: str) -> list[str]:
    prompt, system = program_outcomes_prompt(program, level)
    return parse_json_array(query_ollama(prompt, system), limit=6)


def generate_syllabus(program: str, course: str, level: str, num_units: int) -> dict:
    prompt, system = syllabus_prompt(program, course, level, num_units)
    return parse_json_object(query_ollama(prompt, system))


def generate_textbooks(program: str, course: str, level: str) -> dict:
    prompt, system = textbooks_prompt(program, course, level)
    return parse_json_object(query_ollama(prompt, system))


def generate_youtube_suggestions(program: str, course: str, level: str) -> list[dict]:
    prompt, system = youtube_prompt(program, course, level)
    return parse_json_list_of_objects(query_ollama(prompt, system))
