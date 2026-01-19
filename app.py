from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    # Open frontend file with UTF-8 encoding to handle emojis
    with open("index.html", encoding="utf-8") as file:
        return file.read()

@app.route('/scan', methods=['POST'])
def scan_url():
    url = request.form['url']
    suspicious = False
    reasons = []

    # Pattern checks
    if "http://" in url:
        suspicious = True
        reasons.append("Uses insecure HTTP")
    if "@" in url:
        suspicious = True
        reasons.append("Contains @ symbol")
    if "bit.ly" in url or "tinyurl" in url or "goo.gl" in url:
        suspicious = True
        reasons.append("Uses URL shortener")
    if url.count("//") > 1:
        suspicious = True
        reasons.append("Multiple // found")
    if any(char.isdigit() for char in url.split("//")[-1].split("/")[0]) and url.startswith("http"):
        suspicious = True
        reasons.append("Uses IP address instead of domain")

    # Result styling
    if suspicious:
        result = "<h2 style='color:red; text-align:center;'>⚠️ Suspicious URL</h2>"
    else:
        result = "<h2 style='color:green; text-align:center;'>✅ URL Looks Safe</h2>"

    # Display reasons
    reason_text = "<ul style='color:white;'>"
    for r in reasons:
        reason_text += f"<li>{r}</li>"
    reason_text += "</ul>"

    return f"""
    <html>
    <body style='background-color:#0f172a; font-family: Arial, sans-serif; color:white; display:flex; justify-content:center; align-items:center; height:100vh;'>
        <div style='background-color:#020617; padding:30px; width:450px; border-radius:15px; box-shadow:0 0 20px rgba(0,255,255,0.3); text-align:center;'>
            {result}
            <p style='font-size:16px;'><strong>Scanned URL:</strong> {url}</p>
            <h4>Reasons:</h4>
            {reason_text}
            <br>
            <a href="/" style='text-decoration:none; color:#22d3ee; font-weight:bold;'>🔄 Scan Another URL</a>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
