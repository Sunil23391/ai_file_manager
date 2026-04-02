import shutil, json

def move_file(src: str, dest: str):
    try:
        shutil.move(src, dest)
        return json.dumps({"status":"success","message":"File moved"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})