from flask import Flask, render_template, request, jsonify
from game_logic import computer_move, analyzeboard

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    data = request.json
    board = data['board']
    turn = data['turn']

    # Computer plays only in single-player
    if turn == "computer":
        board = computer_move(board)

    result = analyzeboard(board)
    return jsonify({'board': board, 'result': result})

if __name__ == '__main__':
    app.run(debug=True)
