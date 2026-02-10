from fastapi import FastAPI, UploadFile, File
import whisper
import os
from scoring import reading_score
from fastapi import Form


app = FastAPI(title="Speech Assessment ASR API")

print("Loading Whisper model...")

model = whisper.load_model("small")

print("Model loaded successfully")


@app.get("/")
def root():
    return {"status": "ASR API running"}


@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):

    temp_path = "temp_audio.wav"

    # save uploaded file
    with open(temp_path, "wb") as f:
        f.write(await file.read())

    # run ASR
    result = model.transcribe(
        temp_path,
        language="hi",
        task="transcribe",
        initial_prompt="यह हिंदी भाषा का वाक्य है",
        temperature=0,
        best_of=1,
        beam_size=1
    )

    # delete temp file
    os.remove(temp_path)

    return {
        "transcript": result["text"]
    }

#after add for assesment of audio transcribed by above code

@app.post("/assess")
async def assess_reading(
    file: UploadFile = File(...),
    expected_text: str = Form(...)
):

    temp_path = "temp_audio.wav"

    with open(temp_path, "wb") as f:
        f.write(await file.read())

    # ASR
    result = model.transcribe(
        temp_path,
        language="hi",
        task="transcribe",
        temperature=0
    )

    os.remove(temp_path)

    spoken_text = result["text"]

    # scoring
    score = reading_score(expected_text, spoken_text)

    return {
        "expected": expected_text,
        "spoken": spoken_text,
        "score": score
    }

