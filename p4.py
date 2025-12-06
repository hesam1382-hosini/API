from flask import Flask, jsonify, request

main = Flask(__name__)


@main.route("/gete", methods=["GET"])
def func1():
    info = request.get_json()
    try:
        name = info["name"]
        age = int(info["age"])
    except:
        return "Invalid Input"
    sen = f"{name} is {age} Y.O"
    return sen


@main.route("/poste", methods=["POST"])
def func2():
    info = request.get_json()
    try:
        name = info["name"]
        age = int(info["age"])
    except:
        return "Invalid Input"
    sen = f"{name} is {age} Y.O"
    return sen


if __name__ == "__main__":
    main.run(debug=True)
