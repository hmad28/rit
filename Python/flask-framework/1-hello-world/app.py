# Flask adalah framework dari python
# Django adalah framework dari python

# load library (pustaka) bernama Flask
from flask import Flask

# membuat variabel bernama app
# __name__ adalah konstanta di python
app = Flask(__name__)

# membuat url http://127.0.0.1:5000/
@app.route('/')
def homepage():
    return 'Home Page'

# membuat url http://127.0.0.1:5000/halo-dunia
@app.route('/halo-dunia')
def hello():
    return 'hello world, hammad ganteng bngt asli masyaallah'

if __name__ == '__main__':
    # set True agar tidak harus di compile ulang
    # karena defaultnya false dan harus di compile ulang
    # krn kalo tdk di set true bakalan harus run ulang
    # sedangkan klo dikasih true gk perlu di run ulang, tinggal di refresh browsernya
    app.run(debug=True)