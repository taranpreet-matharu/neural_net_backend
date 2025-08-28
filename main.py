from fastapi import FastAPI, UploadFile, File, Query
import numpy as np
from upload_utils import handle_upload

app = FastAPI()


@app.get("/")
def read_root():
    arr = np.array([1, 2, 3])
    return {"message": "Hello from FastAPI!", "numpy_sum": int(np.sum(arr))}


@app.post("/upload_data")
async def upload_data(
    file: UploadFile = File(...), type: str = Query(..., regex="^(training|test)$")
):
    content = await file.read()
    return handle_upload(content, type)
