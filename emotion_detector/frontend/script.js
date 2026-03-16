const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const resultText = document.getElementById("result");
const ctx = canvas.getContext("2d");

navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => video.srcObject = stream);

function capture() {
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    canvas.toBlob(blob => {
        let formData = new FormData();
        formData.append("image", blob, "face.jpg");

        fetch("http://127.0.0.1:5000/detect-emotion", {
            method: "POST",
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            if (data.emotion) {
                resultText.innerText = "Emotion: " + data.emotion.toUpperCase();
            } else {
                resultText.innerText = "Detection failed";
            }
        });
    });
}
