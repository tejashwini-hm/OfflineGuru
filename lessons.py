from fastapi import APIRouter, UploadFile, File, Form
import os

router = APIRouter()

UPLOAD_FOLDER = "uploads"

# ensure folder exists properly
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@router.post("/upload-lesson")
async def upload_lesson(
    title: str = Form(...),
    description: str = Form(...),
    video: UploadFile = File(...),
    notes: UploadFile = File(...)
):
    video_path = os.path.join(UPLOAD_FOLDER, video.filename)
    pdf_path = os.path.join(UPLOAD_FOLDER, notes.filename)

    with open(video_path, "wb") as f:
        f.write(await video.read())

    with open(pdf_path, "wb") as f:
        f.write(await notes.read())

    return {"message": "Lesson uploaded successfully"}

@router.get("/lessons")
def get_lessons():
    import os

    files = os.listdir("uploads")

    lessons = []
    for file in files:
        lessons.append({
            "title": file,
            "url": f"http://127.0.0.1:8000/uploads/{file}"
        })

    return lessons