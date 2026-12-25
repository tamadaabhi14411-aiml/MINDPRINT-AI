
const pdfInput = document.getElementById("pdfFile");
const fileMessage = document.getElementById("fileMessage");

pdfInput.addEventListener("change", function () {

    const file = pdfInput.files[0];

    if (!file) {
        return;
    }

    if (file.type !== "application/pdf") {
        fileMessage.textContent = "Please upload a PDF file.";
        fileMessage.style.color = "red";
        pdfInput.value = "";
        return;
    }

    if (file.size > 10 * 1024 * 1024) {
        fileMessage.textContent = "File size must be below 10 MB.";
        fileMessage.style.color = "red";
        pdfInput.value = "";
        return;
    }

    fileMessage.textContent = "PDF uploaded successfully: " + file.name;
    fileMessage.style.color = "green";

});
