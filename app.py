from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    
    if request.method == "POST":
        user_input = request.form["message"].lower()
        
        if user_input == "salut":
            message = "cava 222"
        else:
            message = "error"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)