from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="MINDPRINT AI Engine")


class StudentData(BaseModel):
    student_name: str
    student_answer: str
    scores: list[int]


NO_ANSWER = "No answer provided. Understanding not assessed."


def is_no_answer(answer):
    return answer.lower().strip().rstrip(".!?") in {
        "",
        "i don't know",
        "i do not know",
        "no idea",
        "i have no idea"
    }


# EARTH-SUN RELATIONSHIP EXTRACTION
def extract_relationship(sentence):
    sentence = sentence.lower().strip().rstrip(".!?")

    sentence = sentence.replace(
        " does not orbit ", " does not revolve around "
    )
    sentence = sentence.replace(
        " orbits ", " revolves around "
    )

    for action in (
        " does not revolve around ",
        " revolves around "
    ):
        if action in sentence:
            subject, obj = sentence.split(action, 1)
            subject = subject.strip().removeprefix("the ")
            obj = obj.strip().removeprefix("the ")

            return (subject, action.strip(), obj)

    return None


# MISCONCEPTION DETECTION
def detect_misconception(answer):
    answer = answer.lower().strip()

    # NO ANSWER
    if is_no_answer(answer):
        return NO_ANSWER

    # PLANT: PHOTOSYNTHESIS
    if (
        "plant" in answer
        and (
            "photosynthesis" in answer
            or (
                "food" in answer
                and "sunlight" in answer
                and (
                    "make their own" in answer
                    or "produce their own" in answer
                )
            )
        )
    ):
        return "No known misconception detected."

    # PLANT: WATER AND MINERAL ABSORPTION
    if (
        "plant" in answer
        and "soil" in answer
        and ("water" in answer or "minerals" in answer)
        and ("absorb" in answer or "take" in answer)
    ):
        return "No known misconception detected."

    # PLANT: INCORRECT FOOD FROM SOIL
    if (
        "soil" in answer
        and ("food" in answer or "eat" in answer)
    ):
        return "Plants get food directly from soil."

    # CONTRADICTORY ANSWER DETECTION
    normalized = answer.replace(
        " orbits ", " revolves around "
    )
    normalized = normalized.replace(
        " does not orbit ", " does not revolve around "
    )

    if (
        "earth revolves around the sun" in normalized
        and (
            "sun revolves around the earth" in normalized
            or "sun also revolves around the earth" in normalized
            or "earth does not revolve around the sun" in normalized
        )
    ):
        return (
            "Contradictory understanding detected. "
            "Manual review needed."
        )

    # PARTIAL EARTH-SUN UNDERSTANDING
    earth_sun_context = (
        "earth" in answer and "sun" in answer
    )

    uncertainty_words = [
        "not sure",
        "unsure",
        "i am confused",
        "not clear",
        "maybe",
        "i think"
    ]

    motion_words = [
        "move",
        "motion",
        "orbit",
        "revolve"
    ]

    if (
        earth_sun_context
        and any(word in answer for word in uncertainty_words)
        and any(word in answer for word in motion_words)
    ):
        return (
            "Partial understanding: Student recognizes "
            "motion but is unsure of the Earth-Sun relationship."
        )

    # EARTH-SUN RELATIONSHIP
    correct = ("earth", "revolves around", "sun")
    student = extract_relationship(answer)

    if student is None:
        return "Relationship not recognized. Manual review needed."

    if student == correct:
        return "No known misconception detected."

    if student == ("sun", "revolves around", "earth"):
        return "Possible misconception: Sun revolves around Earth."

    if student == ("earth", "does not revolve around", "sun"):
        return "Possible misconception: Correct relationship denied."

    return "Different relationship detected. Manual review needed."


# MASTERY SCORE CALCULATION
def calculate_mastery(scores):
    if not scores:
        return 0

    return round(sum(scores) / len(scores), 2)


# AUTOMATIC PLANT ANSWER SCORING
def evaluate_plant_answer(answer):
    answer = answer.lower().strip()

    misconception = detect_misconception(answer)

    if misconception == "Plants get food directly from soil.":
        return 0

    concepts = [
        ("photosynthesis",),
        ("sunlight", "sun light", "light energy"),
        ("water",),
        ("carbon dioxide", "co2", "co₂"),
        (
            "make their own food",
            "produce their own food",
            "make food",
            "produce food"
        )
    ]

    matched = 0

    for concept in concepts:
        if any(word in answer for word in concept):
            matched += 1

    return matched * 20


# STUDENT ANALYSIS
def analyze_student(data):
    answer = data.student_answer.lower().strip()

    if is_no_answer(answer):
        score = 0
    elif "plant" in answer:
        score = evaluate_plant_answer(answer)
    else:
        score = calculate_mastery(data.scores)

    if score >= 80:
        level = "Mastered"
    elif score >= 60:
        level = "Developing"
    else:
        level = "Needs Improvement"

    return {
        "student_name": data.student_name,
        "misconception": detect_misconception(data.student_answer),
        "mastery_score": score,
        "mastery_level": level
    }


# HOME ENDPOINT
@app.get("/")
def home():
    return {"message": "MINDPRINT AI Engine Running"}


# ANALYZE ENDPOINT
@app.post("/analyze")
def analyze(data: StudentData):
    return analyze_student(data)