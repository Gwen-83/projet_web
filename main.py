from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/reservation')
def reservation():
    return render_template('reservation.html')


@app.route('/billet/<ticket_id>')
def billet(ticket_id):
    return render_template('billet.html')


@app.route('/compte')
def compte():
    return render_template('compte.html')


@app.route('/fidelite')
def fidelite():
    return render_template('fidelite.html')


@app.route('/map')
def map_view():
    return render_template('map.html')

@app.route('/api/search', methods=['POST'])
def api_search():
    # TODO: implémenter la recherche de vols
    raise NotImplementedError()


@app.route('/api/reserve', methods=['POST'])
def api_reserve():
    # TODO: implémenter la réservation
    raise NotImplementedError()


@app.route('/api/generate_ticket', methods=['POST'])
def api_generate_ticket():
    # TODO: générer un billet (PDF+QR)
    raise NotImplementedError()


@app.route('/api/login', methods=['POST'])
def api_login():
    # TODO: authentification
    raise NotImplementedError()


@app.route('/api/passengers', methods=['POST', 'GET'])
def api_passengers():
    # TODO: gestion passagers
    raise NotImplementedError()


if __name__ == '__main__':
    app.run(debug=True)
