from flask import Flask, render_template

app = Flask(__name__)

lessons = [
    {
        "name": "Kaiser Wilhelm II",
        "url": "/kaiser",
        "heading": "Half Term 1"
    },
    {
        "name": "German society and economy in 1890",
        "url": "/society",
        "heading": "Half Term 1"
    },
    {
        "name": "Domestic reforms, Weltpolitik and the Naval Laws",
        "url": "/weltpolitik",
        "heading": "Half Term 1"
    },
    {
        "name": "The impact of the First World War",
        "url": "/ww1",
        "heading": "Half Term 1"
    },
    {
        "name": "The Weimar Constitution",
        "url": "/weimar",
        "heading": "Half Term 1"
    },
    {
        "name": "Political opposition and the Treaty of Versailles",
        "url": "/opposition",
        "heading": "Half Term 1"
    },
    {
        "name": "1923: Invasion of the Ruhr and hyperinflation",
        "url": "/ruhr",
        "heading": "Half Term 1"
    },
    {
        "name": "The early Nazi Party and the Munich Putsch",
        "url": "/munich",
        "heading": "Half Term 2"
    },
    {
        "name": "Stresemann and the 'Golden Years' (1924-29)",
        "url": "/stresemann",
        "heading": "Half Term 2"
    },
    {
        "name": "Reorganising the Nazi Party: the 'Lean Years' (1924-28)",
        "url": "/lean-years",
        "heading": "Half Term 2"
    },
    {
        "name": "The Great Depression and Nazi propaganda (1929-32)",
        "url": "/depression",
        "heading": "Half Term 2"
    },
    {
        "name": "Political intrigue and Hitler becomes Chancellor (1930-33)",
        "url": "/chancellor",
        "heading": "Half Term 2"
    },
    {
        "name": "The Reichstag Fire and the Enabling Act (1933)",
        "url": "/reichstag-fire",
        "heading": "Half Term 2"
    },
    {
        "name": "The Night of the Long Knives, Hindenburg and the Oath of Loyalty (1934)",
        "url": "/long-knives",
        "heading": "Half Term 2"
    },
    {
        "name": "Keeping control: propaganda, the media and the police state",
        "url": "/control",
        "heading": "Half Term 2"
    },
    {
        "name": "How the Nazis controlled women",
        "url": "/women",
        "heading": "Half Term 2"
    },
    {
        "name": "How the Nazis controlled young people",
        "url": "/youth",
        "heading": "Half Term 2"
    },
    {
        "name": "Workers and the economy under the Nazis",
        "url": "/economy",
        "heading": "Half Term 2"
    },
    {
        "name": "How the Nazis controlled the Church",
        "url": "/church",
        "heading": "Half Term 2"
    },
    {
        "name": "Who the Nazis persecuted",
        "url": "/persecution",
        "heading": "Half Term 2"
    },
]

@app.context_processor
def inject_lessons():
    return {"lessons": lessons}


@app.route('/')
def home():
    return render_template('index.html')

# Lesson 1
@app.route('/kaiser')
def kaiser():
    return render_template('kaiser.html')

@app.route('/society')
def society():
    return render_template('society.html')

# Lesson 2
@app.route('/weltpolitik')
def weltpolitik():
    return render_template('weltpolitik.html')

# Lesson 3
@app.route('/ww1')
def ww1():
    return render_template('ww1.html')

@app.route('/weimar')
def weimar():
    return render_template('weimar.html')

# Lesson 4
@app.route('/opposition')
def opposition():
    return render_template('opposition.html')

# Lesson 5
@app.route('/ruhr')
def ruhr():
    return render_template('ruhr.html')

# Lesson 6
@app.route('/munich')
def munich():
    return render_template('munich.html')

# Lesson 7
@app.route('/stresemann')
def stresemann():
    return render_template('stresemann.html')

# Lesson 8
@app.route('/lean-years')
def lean_years():
    return render_template('lean-years.html')

# Lesson 11
@app.route('/depression')
def depression():
    return render_template('depression.html')

# Lesson 12
@app.route('/chancellor')
def chancellor():
    return render_template('chancellor.html')

# Lesson 13
@app.route('/reichstag-fire')
def reichstag_fire():
    return render_template('reichstag-fire.html')

# Lesson 14
@app.route('/long-knives')
def long_knives():
    return render_template('long-knives.html')

# Lesson 15
@app.route('/control')
def control():
    return render_template('control.html')

# Lesson 16
@app.route('/women')
def women():
    return render_template('women.html')

@app.route('/youth')
def youth():
    return render_template('youth.html')

# Lesson 17
@app.route('/economy')
def economy():
    return render_template('economy.html')

# Lesson 18
@app.route('/church')
def church():
    return render_template('church.html')

@app.route('/persecution')
def persecution():
    return render_template('persecution.html')

if __name__ == '__main__':
    app.run(debug=True)
