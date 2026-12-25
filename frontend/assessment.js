const assessmentForm = document.getElementById("assessmentForm");

const loadingMessage = document.getElementById("loadingMessage");
const errorMessage = document.getElementById("errorMessage");
const resultBox = document.getElementById("resultBox");

const submitButton = assessmentForm.querySelector("button");

assessmentForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const studentName = document.getElementById("studentName").value.trim();
    const question = document.getElementById("question").value.trim();
    const studentAnswer = document.getElementById("studentAnswer").value.trim();

    errorMessage.textContent = "";
    resultBox.style.display = "none";

    if (!studentName || !question || !studentAnswer) {
        errorMessage.textContent = "Please fill in all fields.";
        errorMessage.style.color = "red";
        return;
    }

    submitButton.disabled = true;
    submitButton.textContent = "Analyzing...";
    loadingMessage.textContent = "Please wait! Analyzing your answer...";
    loadingMessage.style.color = "blue";

    try {
        const result = await analyzeAnswer({
            studentName,
            question,
            studentAnswer
        });

        document.getElementById("masteryScore").textContent =
            result.masteryScore + "%";

        document.getElementById("masteryLevel").textContent =
            result.masteryLevel;

        document.getElementById("misconception").textContent =
            result.misconception;

        resultBox.style.display = "block";

    } catch (error) {
        errorMessage.textContent =
            "Something went wrong. Please try again.";

        errorMessage.style.color = "red";

    } finally {
        loadingMessage.textContent = "";
        submitButton.disabled = false;
        submitButton.textContent = "Analyze Answer";
    }
});

// Temporary sample analysis.
// This is NOT connected to Abhi's AI engine yet.
async function analyzeAnswer(data) {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve({
                masteryScore: 85,
                masteryLevel: "Good Understanding",
                misconception: "No major misconception identified in this sample result."
            });
        }, 2000);
    });
}