from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import os

app = Flask(__name__)
CORS(app)  # This will enable CORS for all routes

# The path for the CSV file
CSV_FILE = 'submissions.csv'

@app.route('/')
def index():
    """A simple welcome message."""
    return "Welcome to the form submission API!"

@app.route('/submit', methods=['POST'])
def submit():
    """Receives form data and saves it to a CSV file."""
    data = request.form.to_dict()
    
    # Create a DataFrame from the form data
    df = pd.DataFrame([data])
    
    # Check if the CSV file exists
    if os.path.exists(CSV_FILE):
        # Append to the existing file without the header
        df.to_csv(CSV_FILE, mode='a', header=False, index=False)
    else:
        # Create a new file with the header
        df.to_csv(CSV_FILE, index=False)
        
    return jsonify({'message': 'Submission successful!'})

if __name__ == '__main__':
    app.run(debug=True)
