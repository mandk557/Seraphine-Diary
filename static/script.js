 // ==============================
 // SERAPHINE CHAT
 // ==============================

const chatMessages = document.getElementById("chat-messages");
const chatInput = document.getElementById("chat-input");
const sendChat = document.getElementById("send-chat");


function addChatMessage(sender, message) {
    const messageDiv = document.createElement("div");
    const senderElement = document.createElement("strong");
    const messageElement = document.createElement("span");

    senderElement.textContent = sender + ": ";
    messageElement.textContent = message;

    messageDiv.appendChild(senderElement);
    messageDiv.appendChild(messageElement);

    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


async function sendMessage() {
    const message = chatInput.value.trim();

    if (!message || sendChat.disabled) {
        return;
    }

    addChatMessage("You", message);

    chatInput.value = "";
    sendChat.disabled = true;

    try {
        const response = await fetch("/api/mood-ai", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        let data;

        try {
            data = await response.json();
        } catch {
            throw new Error("The server returned an invalid response.");
        }

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        addChatMessage("Seraphine", data.reply);

    } catch (error) {
        console.error("Seraphine Chat Error:", error);

        addChatMessage(
            "Seraphine",
            "Sorry, I couldn't connect. Please try again."
        );

    } finally {
        sendChat.disabled = false;
        chatInput.focus();
    }
}


// Check if chat elements exist on this page
if (chatMessages && chatInput && sendChat) {

    sendChat.addEventListener("click", sendMessage);

    chatInput.addEventListener("keydown", function(event) {
        if (event.key === "Enter" && !sendChat.disabled) {
            sendMessage();
        }
    });
}


// ==============================
// YOUTUBE PLAYER
// ==============================

const youtubeUrl = document.getElementById("youtube-url");
const loadYoutube = document.getElementById("load-youtube");
const youtubeFrame = document.getElementById("youtube-frame");


function extractVideoId(input) {
    const videoIdPattern = /^[a-zA-Z0-9_-]{11}$/;

    // Check if input is already a video ID
    if (videoIdPattern.test(input)) {
        return input;
    }

    try {
        const url = new URL(input);

        const hostname = url.hostname.replace(/^www\./, "");

        let videoId = null;

        // Short YouTube URL
        if (hostname === "youtu.be") {
            videoId = url.pathname.split("/")[1];
        }

        // Regular YouTube URLs
        else if (
            hostname === "youtube.com" ||
            hostname === "m.youtube.com"
        ) {
            // youtube.com/watch?v=VIDEO_ID
            if (url.pathname === "/watch") {
                videoId = url.searchParams.get("v");
            }

            // youtube.com/embed/VIDEO_ID
            else if (url.pathname.startsWith("/embed/")) {
                videoId = url.pathname.split("/")[2];
            }
        }

        // Validate extracted video ID
        if (videoId && videoIdPattern.test(videoId)) {
            return videoId;
        }

        return null;

    } catch {
        return null;
    }
}


function loadVideo() {
    const input = youtubeUrl.value.trim();

    if (!input) {
        alert("Please enter a YouTube URL.");
        return;
    }

    const videoId = extractVideoId(input);

    if (!videoId) {
        alert("Invalid YouTube URL or video ID.");
        return;
    }

    youtubeFrame.src = "https://www.youtube.com/embed/" + videoId;
}


// Check if YouTube elements exist on this page
if (youtubeUrl && loadYoutube && youtubeFrame) {

    loadYoutube.addEventListener("click", loadVideo);

    youtubeUrl.addEventListener("keydown", function(event) {
        if (event.key === "Enter") {
            loadVideo();
        }
    });
}