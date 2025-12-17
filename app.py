from flask import Flask, render_template, request

app = Flask(__name__)

#トップページ
@app.route('/')
def index():
    return render_template('index.html')

#注文ページ
@app.route('/order')
def order():
    return render_template('order.html')

#注文ボタンが押された処理
@app.route('/submit', methods=['POST'])
def submit():

    print(request.form)

    user_name = request.form.get('name')
    kg = request.form.get('quantity')
    return render_template('submit.html', name=user_name, quantity=kg)

if __name__ == '__main__':
    app.run(debug=True)