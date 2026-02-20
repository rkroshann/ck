from flask import Flask, request, render_template, make_response
import hashlib
import base64

app = Flask(__name__)

REAL_FLAG = "vault{FOSSUNITED}"
FAKE_FLAG = "vault{THIS_IS_NOT_THE_REAL_FLAG}"

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    fake_value = ""

    if request.method == "POST":
        user_input = request.form.get("text", "")

        # REAL secret generation
        hashed = hashlib.sha256(REAL_FLAG.encode()).digest()
        b64_flag = base64.b64encode(hashed).decode()

        message = f"Command '{user_input}' executed."

        # Partial decoy shown on page
        fake_value = b64_flag[:20] + "..."

        response = make_response(
            render_template("index.html",
                            message=message,
                            fake_value=fake_value,
                            fake_flag=FAKE_FLAG)
        )

        # 🔥 REAL answer ONLY in cookie
        response.set_cookie("memory_fragment", b64_flag)

        return response

    return render_template("index.html",
                           message=message,
                           fake_value=fake_value,
                           fake_flag=FAKE_FLAG)

if __name__ == "__main__":
    app.run(host="0.0.0.0")
