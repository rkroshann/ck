from flask import Flask, request, render_template, make_response
import hashlib
import base64

app = Flask(__name__)

FLAG = "vault{FOSSUNITED}"

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    fake_value = ""

    if request.method == "POST":
        user_input = request.form.get("text", "")

        # Step 1 — Hash the flag
        hashed = hashlib.sha256(FLAG.encode()).digest()

        # Step 2 — Base64 encode the hash
        b64_flag = base64.b64encode(hashed).decode()

        message = f"Command '{user_input}' executed."

        # Fake/decoy value shown on page
        fake_value = b64_flag[:20] + "..."

        response = make_response(
            render_template("index.html",
                            message=message,
                            fake_value=fake_value)
        )

        # 🔥 REAL answer ONLY in cookie
        response.set_cookie("memory_fragment", b64_flag)

        return response

    return render_template("index.html",
                           message=message,
                           fake_value=fake_value)

if __name__ == "__main__":
    app.run(host="0.0.0.0")