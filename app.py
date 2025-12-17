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
    user_name = request.form.get('name')
    kg = request.form.get('quantity')

    return f"""
    <h1>ご注文ありがとうございます！</h1>
    <p>{user_name} 様</p>
    <p>{kg} のご注文を受け付けました。</p>
    <br>
    <a href="/">トップへ戻る</a>
    """

if __name__ == '__main__':
    app.run(debug=True)