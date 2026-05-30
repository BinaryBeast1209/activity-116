from flask import Flask, render_template, request, session
from groq import Groq
import json

app = Flask(__name__)
app.secret_key = 'secret_key'

# Initialize Groq model
model = Groq('car_concept_model')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_input = request.form['user_input']
        # Generate AI car concept
        concept = model.generate_concept(user_input)
        # Store concept history in session
        if 'concept_history' not in session:
            session['concept_history'] = []
        session['concept_history'].append(concept)
        return render_template('index.html', concept=concept)
    return render_template('index.html')

@app.route('/history')
def history():
    if 'concept_history' in session:
        return render_template('history.html', concepts=session['concept_history'])
    return 'No concept history'

if __name__ == '__main__':
    app.run(debug=True)