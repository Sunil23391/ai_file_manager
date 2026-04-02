import json

def read_file(filepath: str):
    try:
        with open(filepath, "r") as f:
            return json.dumps({"status":"success","content":f.read()})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})