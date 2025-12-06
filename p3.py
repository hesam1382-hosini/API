from flask import Flask, jsonify, request
import time

app = Flask(__name__)


@app.route("/calcbirth", methods=["GET"])
def calc_birth():
    result = request.get_json()
    try:
        name = result["name"]
        age = int(result["age"])
    except:
        return "Invalid Input"
    year = int(time.strftime("%Y"))
    birthYear = year - age
    return f"year birth of {name} is {birthYear}"


if __name__ == "__main__":
    app.run(debug=True)
