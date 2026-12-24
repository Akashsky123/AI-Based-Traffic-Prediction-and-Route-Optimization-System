from flask import Flask, jsonify, render_template, request
from road_network import LOCATIONS
from routing import RoutePlanner

app = Flask(__name__)
planner = RoutePlanner()

@app.get('/')
def home():
    return render_template('index.html', locations=LOCATIONS)

@app.get('/api/locations')
def locations():
    return jsonify(LOCATIONS)

@app.post('/api/route')
def route():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({'error':'Expected a JSON object'}),400
    try:
        source = str(payload.get('source',''))
        destination = str(payload.get('destination',''))
        hour = int(payload.get('hour',8))
        day = int(payload.get('day_of_week',0))
        rain = int(payload.get('rain',0))
        return jsonify(planner.find_routes(source,destination,hour,day,rain))
    except (ValueError,TypeError) as exc:
        return jsonify({'error':str(exc)}),400

if __name__ == '__main__':
    app.run(debug=True,host='127.0.0.1',port=5000)
