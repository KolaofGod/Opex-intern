from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

# Initialize the Flask application
app = Flask(__name__)
# Configure the SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///opex_database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the SQLAlchemy object
db = SQLAlchemy(app)

# Define the database model for interns
class Intern(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    university = db.Column(db.String(100), nullable=False)
    
    grad_year = db.Column(db.Integer, nullable=False)
    statement_of_interest = db.Column(db.Text, nullable=False)
    resume_path = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f'<Intern {self.full_name}>'

# Create the database and tables within the application context
with app.app_context():
    db.create_all()

# Route for the home page
@app.route('/')
def home():
    return render_template('index.html')

# Route for the register page, handles GET and POST requests
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Get data from the form
        full_name = request.form['full_name']
        email = request.form['email']
        phone = request.form['phone']
        university = request.form['university']
        
        grad_year = request.form['grad_year']
        statement_of_interest = request.form['statement_of_interest']
        
        # Handle file upload
        resume = request.files['resume']
        resume_path = f'assets/resumes/{resume.filename}'
        # Create a folder to save resumes if it doesn't exist
        import os
        if not os.path.exists('assets/resumes'):
            os.makedirs('assets/resumes')
        resume.save(resume_path)

        # Create a new Intern object and add to the database
        new_intern = Intern(
            full_name=full_name,
            email=email,
            phone=phone,
            university=university,
                        grad_year=grad_year,
            statement_of_interest=statement_of_interest,
            resume_path=resume_path
        )
        db.session.add(new_intern)
        db.session.commit()

        return redirect(url_for('home'))  # Redirect to home page after submission

    return render_template('register.html')

# Route for the FAQ page
@app.route('/faq')
def faq():
    return render_template('faq.html')

# Admin page route
@app.route('/admin')
def admin():
    interns = Intern.query.all()
    return render_template('admin.html', interns=interns)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)