from flask import Flask, render_template_string, request, url_for
import requests

app = Flask(__name__)

# Your Discord Webhook URL
DISCORD_WEBHOOK = "https://discord.com/api/webhooks/1418958513350250616/rDm8dq5aWxXXD3GbpXoA3y83oePneuXBu18tQh46QvH-kSJt8R55xD6iwAYDB-X3am9d"

# ----------------- MAIN PAGE -----------------
index_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Do You Love Me? 💖</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Poppins:wght@300;500;700&display=swap');
        body {
            margin: 0;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: radial-gradient(circle at top, #1a1a1a, #000);
            font-family: 'Poppins', sans-serif;
            overflow: hidden;
            color: white;
        }
        .card {
            background: rgba(30, 30, 30, 0.85);
            padding: 8vw;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 0 30px rgba(255, 0, 100, 0.4);
            width: 90%;
            max-width: 400px;
        }
        h1 {
            font-size: clamp(24px, 7vw, 40px);
            margin-bottom: 20px;
            font-family: 'Pacifico', cursive;
            color: #ff4da6;
            text-shadow: 0 0 10px #ff4da6, 0 0 20px #ff66cc;
            animation: heartbeat 1.5s infinite;
        }
        button {
            margin: 10px;
            padding: 12px 25px;
            font-size: clamp(16px, 5vw, 24px);
            border: none;
            border-radius: 15px;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }
        .yes {
            background: #ff4da6;
            color: white;
            box-shadow: 0 0 15px #ff4da6;
        }
        .yes:hover {
            transform: scale(1.05);
            background: #ff1a8c;
        }
        .no {
            background: rgba(255, 255, 255, 0.1);
            color: #ccc;
        }
        .no:hover {
            background: rgba(255, 255, 255, 0.2);
            color: white;
        }
        @keyframes heartbeat {
            0%, 100% {transform: scale(1);}
            50% {transform: scale(1.1);}
        }
        .heart {
            position: absolute;
            color: #ff4da6;
            font-size: 20px;
            animation: floatUp 5s linear infinite;
        }
        @keyframes floatUp {
            0% {transform: translateY(100vh) scale(0.5); opacity: 1;}
            100% {transform: translateY(-10vh) scale(1.2); opacity: 0;}
        }
    </style>
</head>
<body>
    <div class="card" id="card">
        <h1>Do You Love Me ? 💕</h1>
        <form action="/yes" method="post" style="display:inline;">
            <button type="submit" class="yes" id="yesBtn">Yes</button>
        </form>
        <button class="no" onclick="noClick()">No</button>
    </div>

    <script>
        let noClicks = 0;

        function noClick() {
            noClicks++;
            alert("No Other Option To Choose , Click on Yes ");
            if(noClicks >= 2){
                moveYes();
            }
        }

        function moveYes(){
            const yesBtn = document.getElementById("yesBtn");
            yesBtn.style.position = "fixed";
            yesBtn.style.zIndex = "1000";
            setInterval(()=>{
                let maxX = window.innerWidth - yesBtn.offsetWidth - 20;
                let maxY = window.innerHeight - yesBtn.offsetHeight - 20;
                yesBtn.style.top = Math.random()*maxY + "px";
                yesBtn.style.left = Math.random()*maxX + "px";
            }, 800);
        }

        function createHearts(){
            const heart = document.createElement("div");
            heart.innerHTML = "❤";
            heart.className = "heart";
            heart.style.left = Math.random()*100 + "vw";
            heart.style.fontSize = (Math.random()*20 + 10) + "px";
            document.body.appendChild(heart);
            setTimeout(()=>heart.remove(),5000);
        }
        setInterval(createHearts,600);
    </script>
</body>
</html>
"""

# ----------------- YES PAGE -----------------
yes_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Yay 💖</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Poppins:wght@300;500;700&display=swap');

        body {
            margin: 0;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: radial-gradient(circle at top, #1a1a1a, #000);
            font-family: 'Poppins', sans-serif;
            overflow: hidden;
            color: white;
        }

        .card {
            background: rgba(30, 30, 30, 0.85);
            padding: 8vw;
            border-radius: 25px;
            text-align: center;
            box-shadow: 0 0 40px rgba(255, 0, 100, 0.4);
            width: 90%;
            max-width: 400px;
            position: relative;
            z-index: 10;
        }

        h1 {
            font-size: clamp(24px, 7vw, 40px);
            font-family: 'Pacifico', cursive;
            color: #ff4da6;
            text-shadow: 0 0 10px #ff4da6, 0 0 20px #ff66cc;
            animation: heartbeat 1.5s infinite;
            margin-bottom: 20px;
        }

        p {
            font-size: clamp(14px, 5vw, 20px);
            margin: 20px 0;
        }

        button {
            margin: 10px;
            padding: 12px 25px;
            font-size: clamp(16px, 5vw, 24px);
            border: none;
            border-radius: 15px;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }

        .yes-btn {
            background: #ff4da6;
            color: white;
            box-shadow: 0 0 15px #ff4da6;
        }
        .yes-btn:hover {
            transform: scale(1.05);
            background: #ff1a8c;
        }

        @keyframes heartbeat {
            0%, 100% {transform: scale(1);}
            50% {transform: scale(1.1);}
        }

        .heart {
            position: absolute;
            font-size: 20px;
            animation: floatUp 5s linear infinite;
            z-index: 1;
        }

        @keyframes floatUp {
            0% {transform: translateY(100vh) scale(0.5); opacity: 1;}
            100% {transform: translateY(-10vh) scale(1.2); opacity: 0;}
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>Love You Too 💖</h1>
        <p>We Have Sent Your Answer To Narzo 💕</p>
        <p>Enjoy His Favourite Music 🎶</p>
        <form action="/about" method="get">
            <button type="submit" class="yes-btn">About Narzo</button>
        </form>
    </div>

    <!-- Local MP3 autoplay -->
    <audio id="loveSong" autoplay loop>
        <source src="{{ url_for('static', filename='ishq.mp3') }}" type="audio/mpeg">
    </audio>

    <script>
        // Floating hearts same as homepage
        function createHearts(){
            const heart = document.createElement("div");
            heart.innerHTML = "❤";
            heart.className = "heart";
            heart.style.left = Math.random()*100 + "vw";
            heart.style.fontSize = (Math.random()*20 + 10) + "px";
            heart.style.color = (Math.random() > 0.5) ? "#ff4da6" : "#ff66cc";
            document.body.appendChild(heart);
            setTimeout(()=>heart.remove(),5000);
        }
        setInterval(createHearts,600);
    </script>
</body>
</html>
"""



# ----------------- ABOUT PAGE -----------------
about_html = """
<!DOCTYPE html>
<html>
<head>
    <title>N A R Z O !</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Poppins:wght@300;400;500;700&display=swap');

        body {
            margin: 0;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: radial-gradient(circle at top, #111, #000);
            font-family: 'Poppins', sans-serif;
            overflow: hidden;
            color: white;
        }

        .card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            padding: 8vw;
            border-radius: 25px;
            text-align: center;
            box-shadow: 0 0 40px rgba(255, 255, 255, 0.1);
            width: 90%;
            max-width: 400px;
            position: relative;
            z-index: 10;
        }

        h1 {
            font-family: 'Pacifico', cursive;
            font-size: clamp(24px, 7vw, 40px);
            color: #ff4da6;
            text-shadow: 0 0 10px #ff4da6, 0 0 20px #ff66cc;
            margin-bottom: 20px;
        }

        p {
            font-size: clamp(14px, 5vw, 18px);
            margin: 15px 0;
            line-height: 1.5;
            color: #ddd;
        }

        button {
            margin-top: 20px;
            padding: 12px 25px;
            font-size: clamp(16px, 5vw, 22px);
            border: none;
            border-radius: 15px;
            cursor: pointer;
            background: rgba(255, 77, 166, 0.8);
            color: white;
            box-shadow: 0 0 15px rgba(255, 77, 166, 0.5);
            transition: all 0.3s ease;
        }

        button:hover {
            transform: scale(1.05);
            background: rgba(255, 77, 166, 1);
        }

        .heart {
            position: absolute;
            font-size: 20px;
            animation: floatUp 5s linear infinite;
            z-index: 1;
        }

        @keyframes floatUp {
            0% {transform: translateY(100vh) scale(0.5); opacity: 1;}
            100% {transform: translateY(-10vh) scale(1.2); opacity: 0;}
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>About Me ✨</h1>
        <p>Hello! Welcome to my Heart 💖</p>
        <p>Fun Fact : Now You Have All Copyrights Of My Heart 😅</p>
        <p>Everything is made with ❤️ and a little bit of 🧠 </p>
        <p>Its A Devloper's Method Of Propose 🌹</p>
                <p>     Devloped By Narzo With ❤️ </p>
        <button onclick="alert('For Knowing More , DM On DC:@narzox7')">More Info</button>
    </div>

    <script>
        // Floating hearts for subtle effect
        function createHearts(){
            const heart = document.createElement("div");
            heart.innerHTML = "❤";
            heart.className = "heart";
            heart.style.left = Math.random()*100 + "vw";
            heart.style.fontSize = (Math.random()*20 + 10) + "px";
            heart.style.color = (Math.random() > 0.5) ? "#ff4da6" : "#ff66cc";
            document.body.appendChild(heart);
            setTimeout(()=>heart.remove(),5000);
        }
        setInterval(createHearts, 800);
    </script>
</body>
</html>
"""


# ----------------- ROUTES -----------------
@app.route("/", methods=["GET"])
def index():
    return render_template_string(index_html)

@app.route("/yes", methods=["POST"])
def yes():
    requests.post(DISCORD_WEBHOOK, json={"content": "# Her Answer Is Yes , @narzox7 💖"})
    return render_template_string(yes_html)

@app.route("/about", methods=["GET"])
def about():
    return render_template_string(about_html)

if __name__ == "__main__":
    app.run(debug=True)
