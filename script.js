
const urlInput = document.getElementById("urlInput");
const generateBtn = document.getElementById("generateBtn");
const saveBtn = document.getElementById("saveBtn");
const qrContainer = document.getElementById("qrContainer");
const statusText = document.getElementById("status");

let qrCode = null;

// Generate QR Code
function generateQR() {

    const url = urlInput.value.trim();

    if (!url) {
        showStatus("Please enter a link first!", false);
        urlInput.focus();
        return;
    }

    // Validate URL
    let validURL;

    try {
        validURL = new URL(url);
    } catch {
        showStatus("Please enter a valid URL.", false);
        return;
    }

    if (
        validURL.protocol !== "http:" &&
        validURL.protocol !== "https:"
    ) {
        showStatus(
            "Enter a link starting with http:// or https://",
            false
        );
        return;
    }

    // Clear previous QR Code
    qrContainer.innerHTML = "";

    try {

        qrCode = new QRCode(qrContainer, {
            text: url,
            width: 220,
            height: 220,
            colorDark: "#000000",
            colorLight: "#ffffff",
            correctLevel: QRCode.CorrectLevel.H
        });

        saveBtn.disabled = false;

        showStatus(
            "QR Code generated successfully!",
            true
        );

    } catch (error) {

        qrContainer.innerHTML = "";
        saveBtn.disabled = true;

        showStatus(
            "Something went wrong. Please try again.",
            false
        );

        console.error(error);
    }
}

// Save QR Code as PNG
function saveQR() {

    if (!qrCode) {
        showStatus("Generate a QR Code first!", false);
        return;
    }

    const canvas = qrContainer.querySelector("canvas");
    const image = qrContainer.querySelector("img");

    let imageURL;

    if (canvas) {
        imageURL = canvas.toDataURL("image/png");
    } else if (image && image.src) {
        imageURL = image.src;
    } else {
        showStatus("QR Code is not ready yet.", false);
        return;
    }

    const downloadLink = document.createElement("a");

    downloadLink.href = imageURL;
    downloadLink.download = "my_qr_code.png";

    document.body.appendChild(downloadLink);
    downloadLink.click();
    downloadLink.remove();

    showStatus("QR Code saved successfully!", true);
}

// Status message
function showStatus(message, success) {

    statusText.textContent = message;

    statusText.style.color = success
        ? "#10B981"
        : "#F87171";
}

// Button events
generateBtn.addEventListener("click", generateQR);

saveBtn.addEventListener("click", saveQR);

// Press Enter to generate
urlInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        generateQR();
    }

});
