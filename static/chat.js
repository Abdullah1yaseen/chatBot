var chatBox = document.getElementById("chat");
var messagInput = document.getElementById("message");
var sendButtn = document.getElementById("send-btn");

function addMessage(text, who) {
    var newMessage = document.createElement("div");
    newMessage.className = "message" + who;
    newMessage.innerText = text;
    chatBox.appendChild(newMessage);
}

function sendMessage() {
    var text = messagInput.value;

    if (text.trim() === "") {
        return
    }

    addMessage(text, "user");
    messagInput.value = "";
    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-type": "application/json"
        },
        body: JSON.stringify({ message: text })
    })
        .then(function (response) {
            return response.json();
        })
        .then(function (data) {
            addMessage(data.reply, "bot");
        })
}

sendButtn.onclick = sendMessage;

messagInput.onkeydown = function (event) {
    if (event.key === "Enter") {
        sendMessage();
    }
}