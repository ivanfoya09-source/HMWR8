from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route('/user', methods=['POST'])
def user():
    data = request.get_json()

    if not data or "username" not in data:
        app.logger.warning("Ім'я користувача не вказано в запит")
        return jsonify({"error": "Username is required"}), 400

    username = data["username"]
    app.logger.info(f"User '{username}' has logged in")

    return jsonify({"message": f"Hello, {username}"}), 200

if __name__ == '__main__':
    app.run(debug=True)