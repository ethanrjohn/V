from flask import Flask, render_with_template, render_template, request

app = Flask(__name__)

def count_vowels(text):
    """Helper function to count vowels in a string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

@app.route('/', methods=['GET', 'POST'])
def index():
    count = None
    user_input = ""
    
    if request.method == 'POST':
        user_input = request.form.get('user_string', '')
        count = count_vowels(user_input)
        
    return render_template('index.html', count=count, user_input=user_input)

if __name__ == '__main__':
    app.run(debug=True)