from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.sqlite3'
db = SQLAlchemy(app)


class Student(db.Model):
    student_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    roll_number = db.Column(db.String, unique = True, nullable = False)
    first_name = db.Column(db.String, nullable = False)
    last_name = db.Column(db.String)


class Course(db.Model):
    courses = {'course_1':1, 'course_2':2, 'course_3':3, 'course_4':4}
    course_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    course_code = db.Column(db.String, unique = True, nullable = False)
    course_name = db.Column(db.String, nullable = False)
    course_description = db.Column(db.String)


class Enrollment(db.Model):
    enrollment_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    estudent_id = db.Column(db.Integer, db.ForeignKey("student.student_id"), nullable = False)
    ecourse_id = db.Column(db.Integer, db.ForeignKey("course.course_id"), nullable = False)


@app.route('/')
def home():
    student_data = Student.query.all()
    return render_template('index.html', student_data = student_data)

@app.route('/student/create', methods=['GET', 'POST'])
def add_student():
    if request.method == 'GET':
        return render_template('create_student.html')
    else:
        roll = request.form.get('roll')
        first= request.form.get('f_name')
        last = request.form.get('l_name')

        exists = Student.query.filter_by(roll_number=roll).first()

        if not exists:
            student = Student(
                        roll_number = roll,
                        first_name = first,
                        last_name = last
                    )
            db.session.add(student)
            db.session.commit()
            
            courses = request.form.getlist('courses')
            for course in courses:
                enroll = Enrollment(estudent_id = student.student_id, ecourse_id=Course.courses[course])
                db.session.add(enroll)
                db.session.commit()
            

            return redirect(url_for('home'))
        else:
            return render_template('error.html')

        
@app.route('/student/<int:student_id>/update', methods=['GET', 'POST'])
def update_student(student_id):
    if request.method == 'GET':
        current_student = Student.query.filter_by(student_id=student_id).first()
        enrollments = Enrollment.query.filter_by(estudent_id=student_id).all() 
        cids = [ enroll.ecourse_id for enroll in enrollments ]
        return render_template("update.html", current = current_student, cids = cids)
    
    else:
        student = Student.query.filter_by(student_id=student_id).first()
        student.first_name = request.form.get("f_name")
        student.last_name = request.form.get("l_name")

        enroll = Enrollment.query.filter_by(estudent_id = student_id).all()
        for e in enroll:
            db.session.delete(e)

        courses = request.form.getlist('courses')
        for course in courses:
            new_enroll = Enrollment(estudent_id=student.student_id, ecourse_id=Course.courses[course])
            db.session.add(new_enroll)
        db.session.commit()

        db.session.commit()

        return redirect(url_for('home'))

@app.route('/student/<int:student_id>/delete')
def delete_student(student_id):
    student = Student.query.filter_by(student_id=student_id).first()
    enrollments = Enrollment.query.filter_by(estudent_id=student_id).all()

    for enroll in enrollments:
        db.session.delete(enroll)

    db.session.delete(student)
    db.session.commit()

    return redirect(url_for('home'))

@app.route('/student/<int:student_id>')
def student_details(student_id):
    student = Student.query.filter_by(student_id=student_id).first()
    enrollments = Enrollment.query.filter_by(estudent_id=student_id).all()
    cids = [ e.ecourse_id for e in enrollments ]
    courses = Course.query.filter(Course.course_id.in_(cids)).all()

    return render_template('details.html', sdata = student, cs=courses)

if __name__=='__main__':
    app.run(debug=True)

