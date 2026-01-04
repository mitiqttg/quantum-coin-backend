from flask import Flask, jsonify
from flask_cors import CORS
from quantum import flip_coin

app = Flask(__name__)
CORS(app)

@app.route('/flip', methods=['GET'])
def get_flip():
    # Call the quantum computer
    result = flip_coin()
    
    # Send the result back as JSON
    return jsonify({'result': result})

if __name__ == '__main__':
    print("Quantum Server Running on http://127.0.0.1:5000")
    app.run(debug=True)