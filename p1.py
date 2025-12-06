from flask import Flask, jsonify
import time

main = Flask(__name__)


@main.route("/time")
def gettime():
    mytime = time.strftime("%Y-%m-%d %H:%M:%S")
    return jsonify({"time": mytime})


if __name__ == "__main__":
    main.run(debug=True)
