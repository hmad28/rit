from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

valid_names = ['lele', 'lenafa', 'len', 'lenafa rizqia', 'lenafa rizqia azzahra']

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name', '').lower()
        if name in valid_names:
            return redirect(url_for('question'))
        else:
            return render_template('not_found.html')
    return render_template('index.html')

@app.route('/question')
def question():
    return render_template('question.html')

if __name__ == '__main__':
    app.run(debug=True)
