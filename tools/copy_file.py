import shutil, json

def copy_file(src: str, dest: str):
    try:
        shutil.copy(src, dest)
        return json.dumps({"status":"success","message":"File copied"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})