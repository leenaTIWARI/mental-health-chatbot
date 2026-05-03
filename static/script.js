function sendMessage() {
    let input = document.getElementById("user-input");
    let message = input.value;

    if(message.trim() === "") return;

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `<div class="user">${message}</div>`;

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({message: message})
    })
    .then(res => res.json())
    .then(data => {
        chatBox.innerHTML += `<div class="bot">${data.reply}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    });

    input.value = "";
}
function send(){
let msg=document.getElementById("msg").value;

fetch("/chat",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({message:msg})
})
.then(r=>r.json())
.then(data=>{
document.getElementById("chat-box").innerHTML +=
"<p><b>You:</b>"+msg+"</p>";
document.getElementById("chat-box").innerHTML +=
"<p><b>Bot:</b>"+data.reply+"</p>";

document.getElementById("emotion").innerHTML =
"Detected Mood: "+data.emotion;
});
}