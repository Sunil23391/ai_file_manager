import json

def write_file(filepath: str, content: str):
    try:
        with open(filepath, "w") as f:
            f.write(content)
        return json.dumps({"status":"success","message":"File written"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})