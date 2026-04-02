import os, json

def list_files(path: str):
    try:
        if not os.path.exists(path):
            return json.dumps({"status":"error","message":"Path does not exist"})
        return json.dumps({"status":"success","files":os.listdir(path)})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})