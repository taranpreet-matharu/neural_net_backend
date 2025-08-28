import os
import zipfile
from fastapi.responses import JSONResponse


def handle_upload(file, type: str):
    target_dir = os.path.join("data", type)
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    # Clear previous files in target_dir
    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)
        if os.path.isfile(file_path) or os.path.islink(file_path):
            os.unlink(file_path)
        elif os.path.isdir(file_path):
            import shutil

            shutil.rmtree(file_path)

    temp_zip_path = os.path.join(target_dir, "temp_upload.zip")
    with open(temp_zip_path, "wb") as f:
        content = file
        f.write(content)

    try:
        with zipfile.ZipFile(temp_zip_path, "r") as zip_ref:
            for member in zip_ref.namelist():
                # Avoid creating subfolders, extract files directly
                filename = os.path.basename(member)
                if not filename:
                    continue
                with zip_ref.open(member) as source, open(
                    os.path.join(target_dir, filename), "wb"
                ) as target:
                    target.write(source.read())
    except zipfile.BadZipFile:
        if os.path.exists(temp_zip_path):
            os.remove(temp_zip_path)
        return JSONResponse(status_code=400, content={"error": "Invalid zip file."})

    # Ensure the zip file is closed before deleting
    if os.path.exists(temp_zip_path):
        os.remove(temp_zip_path)
    return {"message": f"Data uploaded and extracted to {target_dir}"}
