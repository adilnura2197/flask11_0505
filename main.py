from flask import Flask

app = Flask(__name__)

@app.route('/country')
def country():
    return f"Ozbekiston"

@app.route('/capital')
def capital():
    return f"Poytaxt Toshkent"

@app.route('/language')
def language():
    return f"Davlat tili o‘zbek tili"
 
    
if __name__ == '__main__':
    app.run(debug=True)
