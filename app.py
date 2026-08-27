from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    time_of_day = request.form['time']

    if time_of_day.lower() == 'morning':
        message = "Good Morning! ☀️"
    elif time_of_day.lower() == 'afternoon':
        message = "Good Afternoon! 🌤️"
    elif time_of_day.lower() == 'evening':
        message = "Good Evening! 🌙"
    else:
        message = "Hello! 👋"

    return render_template('result.html', message=message)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=10000)
