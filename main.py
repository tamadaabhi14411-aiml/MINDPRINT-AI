
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="MINDPRINT AI Engine")


class StudentData(BaseModel):
    student_name: str
    student_answer: str
    scores: list[int]


def detect_misconception(answer):

    answer = answer.lower()

    if "soil" in answer and ("food" in answer or "eat" in answer):
        return "Plants get food directly from soil."

    return "No known misconception detected."


def calculate_mastery(scores):

    if not scores:
        return 0

    return round(sum(scores) / len(scores), 2)


def analyze_student(data):

    score = calculate_mastery(data.scores)

    if score >= 80:
        level = "Mastered"
    elif score >= 60:
        level = "Developing"
    else:
        level = "Needs Improvement"

    return {
        "student_name": data.student_name,
        "misconception": detect_misconception(
            data.student_answer
        ),
        "mastery_score": score,
        "mastery_level": level
    }


@app.get("/")
def home():
    return {"message": "MINDPRINT AI Engine Running"}


@app.post("/analyze")
def analyze(data: StudentData):
    return analyze_student(data)
