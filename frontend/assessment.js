
const assessmentForm = document.getElementById("assessmentForm");
const answerMessage = document.getElementById("answerMessage");

assessmentForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const selectedAnswer = document.querySelector(
        'input[name="answer"]:checked'
    );

    if (!selectedAnswer) {
        answerMessage.textContent = "Please select an answer first.";
        answerMessage.style.color = "red";
        return;
    }

    answerMessage.textContent = "Your answer has been submitted successfully!";
    answerMessage.style.color = "green";
});
