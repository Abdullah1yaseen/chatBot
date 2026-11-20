var chatBox = document.getElementById("chat");
var messagInput = document.getElementById("message");
var sendButtn = document.getElementById("send-btn");

function addMessage(text, who) {
    var newMessage = document.createElement("div");
    newMessage.className = "message" + who;
    newMessage.innerText = text;
    chatBox.appendChild(newMessage);
}