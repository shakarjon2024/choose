from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=["GET", "POST"])
def choose():
    if request.method == "POST":
        color = request.form.get("color")
        return f"Siz tanladingiz: {color}"
    
    return render_template('select.html')



if __name__ == '__main__':
    app.run(debug=True)
