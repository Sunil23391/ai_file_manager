import os, json

def delete_file(filepath: str):
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
            return json.dumps({"status":"success","message":"File deleted"})
        return json.dumps({"status":"error","message":"File not found"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})