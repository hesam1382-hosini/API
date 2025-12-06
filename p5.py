from flask import Flask, request

app = Flask(__name__)


@app.route("/test", methods=["GET"])
def test():
    info = request.get_json()
    try:
        name = str(info["name"])
        try:
            age = int(info["age"])
        except:
            return "Just enter number for age !!!", 400
    except:
        return "Invalid Input", 404
    sen = f"{name} is {age} Y.O"
    return sen, 200


if __name__ == "__main__":
    app.run(debug=True)
