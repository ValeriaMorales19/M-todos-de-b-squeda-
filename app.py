from flask import Flask, render_template, request, jsonify
import random
import time

app = Flask(__name__)

# Rutas principales
@app.route('/')
def index():
    return render_template('index.html')

# Generar datos aleatorios
@app.route('/generate', methods=['POST'])
def generate():
    data_type = request.json.get('type')
    if data_type == 'random':
        size = random.randint(10, 60)
        data = [random.randint(0, 999) for _ in range(size)]
    elif data_type == 'sorted':
        size = random.randint(10, 60)
        data = sorted([random.randint(0, 999) for _ in range(size)])
    elif data_type == 'custom':
        custom_data = request.json.get('data', [])
        data = [int(x) for x in custom_data if isinstance(x, int) or (isinstance(x, str) and x.isdigit())]
    else:
        return jsonify({'error': 'Tipo de datos no válido'}), 400
    return jsonify({'data': data})

# Búsqueda secuencial
@app.route('/sequential_search', methods=['POST'])
def sequential_search():
    data = request.json.get('data', [])
    target = request.json.get('target')
    results = []
    comparisons = 0
    start_time = time.perf_counter()
    for idx, val in enumerate(data):
        comparisons += 1
        if val == target:
            results.append({'index': idx, 'value': val, 'position': idx + 1})
    exec_time = (time.perf_counter() - start_time) * 1000
    return jsonify({
        'results': results,
        'comparisons': comparisons,
        'time': f'{exec_time:.4f} ms',
        'found': len(results) > 0
    })

# Búsqueda binaria
@app.route('/binary_search', methods=['POST'])
def binary_search():
    data = request.json.get('data', [])
    target = request.json.get('target')
    results = []
    comparisons = 0
    left, right = 0, len(data) - 1
    start_time = time.perf_counter()
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if data[mid] == target:
            # Buscar todas las ocurrencias
            l, r = mid - 1, mid + 1
            results.append({'index': mid, 'value': data[mid], 'position': mid + 1})
            while l >= 0 and data[l] == target:
                results.append({'index': l, 'value': data[l], 'position': l + 1})
                l -= 1
                comparisons += 1
            while r < len(data) and data[r] == target:
                results.append({'index': r, 'value': data[r], 'position': r + 1})
                r += 1
                comparisons += 1
            break
        elif data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    exec_time = (time.perf_counter() - start_time) * 1000
    return jsonify({
        'results': sorted(results, key=lambda x: x['position']),
        'comparisons': comparisons,
        'time': f'{exec_time:.4f} ms',
        'found': len(results) > 0
    })

if __name__ == '__main__':
    app.run(debug=True)