import os
from utils import *
import re
from llama_query import *
import ast


diary_entries_notebook_path = get_param_value("config.txt", "OBSIDIAN_VAULT_PATH") + get_param_value("config.txt", "DIARY_ENTRIES_PATH")

assesment_entries_notebook_path = get_param_value("config.txt", "OBSIDIAN_VAULT_PATH") + get_param_value("config.txt", "ASSESMENT_PATH")


categories = extract_categories_config("config.txt", "ENTRIES_CATEGORIES")


def get_obsydian_notes_paths(noteboook_folder_path):
    notes_filenames = []
    for root, folders, files in os.walk(noteboook_folder_path):
        for file in files:
            if file.endswith(".md"):
                notes_filenames.append(file)
        return notes_filenames

def parse_diary_entry(noteboook_file_path):
    diary_entries = []
    with open(noteboook_file_path, "r") as f:

        text = f.read()

        text = text.replace("\r\n", "\n").replace("\r", "\n").strip()

        # Split each entry starting with **Date:**
        blocks = re.split(r"(?=\*\*Date:\*\*)", text)
        blocks = [b.strip() for b in blocks if b.strip()]

        results = []

        for block in blocks:
            entry = {}

            # Simple 1-line fields
            fields = categories
            for field in fields:
                pattern = rf"\*\*{field}:\*\*\s*(.*)"
                match = re.search(pattern, block)
                entry[field] = match.group(1).strip() if match else ""

            # MULTILINE CONTENT FIELD
            content_match = re.search(
                r"\*\*Content:\*\*\s*([\s\S]*?)(?=\n\*\*Date:\*\*|$)",
                block
            )

            if content_match:
                entry["Content"] = content_match.group(1).strip()
            else:
                entry["Content"] = ""

            results.append(entry)
            return results

def get_assessment_file_name(date):
    return f"{date.replace("/", "_")}.md"


def assessment_exists(date):
    return  os.path.exists(  assesment_entries_notebook_path + '\\' + get_assessment_file_name(date))

def save_assessment(assessment_path, date ,assessment_content):
    file_path = os.path.join(assessment_path, get_assessment_file_name(date))

    # Write the content
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(assessment_content)


file_path = get_obsydian_notes_paths(diary_entries_notebook_path)

entries = parse_diary_entry(diary_entries_notebook_path +'\\' +  file_path[0])

content = entries[0]["Content"]
date = entries[0]["Date"]

if not assessment_exists(date):
    print("Assessing entry from", date )
    assessment = ask_llama(content)
    save_assessment(assesment_entries_notebook_path, date, assessment)
else:
    print("Assessment of ", date , " already exists")

