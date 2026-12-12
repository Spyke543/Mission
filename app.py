from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World"
    
@app.route('/map')
def map():
    return render_template('map.html')
    
@app.route('/about')
def about():
    return render_template('about.html')
    
if __name__ == '__main__':
    app.run(debug=True)