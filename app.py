from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/gps')
def gps():
    location = {
        "classroom": "Block A",
        "latitude": 12.9716,
        "longitude": 77.5946
    }
    return jsonify(location)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)