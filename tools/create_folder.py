import os, json

def create_folder(folder_name: str):
    try:
        os.makedirs(folder_name, exist_ok=True)
        return json.dumps({"status":"success","message":f"Created {folder_name}"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})