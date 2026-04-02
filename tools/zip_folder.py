import shutil, json

def zip_folder(path: str, output_zip: str):
    try:
        shutil.make_archive(output_zip, 'zip', path)
        return json.dumps({"status":"success","message":"Folder zipped"})
    except Exception as e:
        return json.dumps({"status":"error","message":str(e)})