import shutil, os, json

def delete_folder(folder_name: str):
    try:
        if os.path.exists(folder_name):
            shutil.rmtree(folder_name)
            return json.dumps({"status":"success","message":f"Deleted {folder_name}"})
        return json.dumps({"status":"error","message":"Folder not found"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})