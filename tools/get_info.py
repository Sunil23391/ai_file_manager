import os, json, time

def file_info(path: str):
    try:
        if not os.path.exists(path):
            return json.dumps({"status":"error","message":"Not found"})

        info = os.stat(path)

        return json.dumps({
            "status":"success",
            "info":{
                "size": info.st_size,
                "created": time.ctime(info.st_ctime),
                "modified": time.ctime(info.st_mtime)
            }
        })
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})