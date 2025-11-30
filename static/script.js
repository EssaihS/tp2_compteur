const counterValue = document.getElementById('counter-value');
const btnIncrement = document.getElementById('btn-increment');
const btnDecrement = document.getElementById('btn-decrement');
const connectionStatus = document.getElementById('connection-status');

let socket = new WebSocket(`ws://${window.location.host}/ws`);

socket.onopen = () => {
    connectionStatus.textContent = "Connecté en temps réel (WebSocket)";
    connectionStatus.classList.add("connected");
};

socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    counterValue.textContent = data.counterValue;
};

socket.onclose = () => {
    connectionStatus.textContent = " Déconnecté du serveur WebSocket";
    connectionStatus.classList.add("disconnected");
};

async function sendRequest(url) {
    try {
        await fetch(url, { method: "POST" });
    } catch (error) {
        console.error("Erreur:", error);
    }
}


btnIncrement.addEventListener('click', () => {
    sendRequest('/increment');
});

btnDecrement.addEventListener('click', () => {
    sendRequest('/decrement');
});

window.addEventListener('load', async () => {
    const response = await fetch('/get-counter');
    const data = await response.json();
    counterValue.textContent = data.counterValue;
});
