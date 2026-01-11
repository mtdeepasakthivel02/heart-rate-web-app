const video = document.getElementById("video");
const result = document.getElementById("result");

navigator.mediaDevices.getUserMedia({ video: true })
.then(stream => video.srcObject = stream);

const canvas = document.createElement("canvas");
const ctx = canvas.getContext("2d");

setInterval(() => {
  canvas.width = 320;
  canvas.height = 240;
  ctx.drawImage(video, 0, 0, 320, 240);

  fetch("/process", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      image: canvas.toDataURL("image/jpeg")
    })
  })
  .then(r => r.json())
  .then(d => {
    if (d.bpm)
      result.innerText = "Heart Rate: " + d.bpm + " BPM";
  });
}, 100);
