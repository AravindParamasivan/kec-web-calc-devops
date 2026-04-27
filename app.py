from flask import Flask, render_template_string, request
import platform

app = Flask(__name__)

# This is the HTML layout with a Form
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>KEC DevOps Web Project</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; text-align: center; background-color: #f4f7f6; padding: 50px; }
        .card { background: white; padding: 30px; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); display: inline-block; }
        input { padding: 10px; margin: 5px; border-radius: 5px; border: 1px solid #ddd; }
        button { padding: 10px 20px; background-color: #3498db; color: white; border: none; border-radius: 5px; cursor: pointer; }
        .result { margin-top: 20px; font-size: 1.2em; color: #2c3e50; font-weight: bold; }
    </style>
</head>
<body>
    <div class="card">
        <h2 style="color: #2c3e50;">KEC DevOps Web Calculator v2.0</h2>
        <p>Student: <b>Aravind P</b> | OS: <b>{{ os_info }}</b></p>
        <hr>
        <form method="POST">
            <input type="number" name="num1" placeholder="First Number" required step="any">
            <input type="text" name="op" placeholder="Operator (+,-,*,/)" required style="width: 120px;">
            <input type="number" name="num2" placeholder="Second Number" required step="any">
            <br><br>
            <button type="submit">Calculate</button>
        </form>

        {% if result is not none %}
            <div class="result">
                Result: {{ n1 }} {{ operator }} {{ n2 }} = {{ result }}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    n1 = n2 = op = None
    os_info = platform.system()
    
    if request.method == 'POST':
        try:
            n1 = float(request.form['num1'])
            n2 = float(request.form['num2'])
            op = request.form['op']
            
            if op == '+': result = n1 + n2
            elif op == '-': result = n1 - n2
            elif op == '*': result = n1 * n2
            elif op == '/': result = n1 / n2 if n2 != 0 else "Error (Div/0)"
            else: result = "Invalid Operator"
        except Exception as e:
            result = f"Error: {str(e)}"
            
    return render_template_string(HTML_TEMPLATE, result=result, n1=n1, n2=n2, operator=op, os_info=os_info)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)