from ollama import chat
from config.settings import MODEL_NAME, SYSTEM_PROMPT
from tools import create_folder, delete_folder, list_files, copy_file, move_file
from tools import read_file, write_file, delete_file, file_info, zip_folder

TOOLS = {
    "create_folder": create_folder,
    "delete_folder": delete_folder,
    "list_files": list_files,
    "copy_file": copy_file,
    "move_file": move_file,
    "read_file": read_file,
    "write_file": write_file,
    "delete_file": delete_file,
    "file_info": file_info,
    "zip_folder": zip_folder,
}

def ai_chat(messages):
    return chat(model=MODEL_NAME, messages=messages, tools=list(TOOLS.values()))