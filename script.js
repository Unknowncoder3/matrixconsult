async function send(){

  const input = document.getElementById("input");
  const chat = document.getElementById("chat");

  const msg = input.value.trim();
  if(!msg) return;

  // Show user message
  chat.innerHTML += `<div class="message user">${msg}</div>`;
  input.value="";

  // Typing indicator
  const typing = document.createElement("div");
  typing.className="typing";
  typing.innerText="Matrix is typing...";
  chat.appendChild(typing);

  try{

    const res = await fetch("http://127.0.0.1:5000/api/chat",{
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({message:msg})
    });

    const data = await res.json();

    typing.remove();

    // Show bot reply
    chat.innerHTML += `<div class="message bot">${data.reply}</div>`;

  }catch(e){

    typing.remove();

    chat.innerHTML += `<div class="message bot">
      Connection error. Is your Flask server running?
    </div>`;
  }

  chat.scrollTop = chat.scrollHeight;
}

// Enter key support
document.getElementById("input").addEventListener("keydown", e=>{
  if(e.key === "Enter") send();
});
