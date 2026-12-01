from flask import Flask, render_template, request
from database import get_card

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    code = request.args.get('code', '').strip()
    card = None
    not_found = False

    if code:
        card = get_card(code)
        if card is None:
            not_found = True

    return render_template('index.html', code=code, card=card, not_found=not_found)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)  