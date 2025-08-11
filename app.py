from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # simple placeholder - replace with DB or email logic
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        print('Contact form:', name, email)
        return redirect(url_for('index'))
    return render_template('index.html')
