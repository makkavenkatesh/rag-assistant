async function askQuestion() {

    const input = document.getElementById("question");
    const question = input.value;

    const messages = document.getElementById("messages");

    // show user message
    messages.innerHTML += `<div class="user">${question}</div>`;

    input.value = "";

    // loading message
    messages.innerHTML += `<div class="bot">Thinking...</div>`;

    const response = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            question: question
        })
    });

    const data = await response.json();

    // remove thinking text
    messages.lastChild.remove();

    // show bot answer
    messages.innerHTML += `<div class="bot">${data.answer}</div>`;

    messages.scrollTop = messages.scrollHeight;
}