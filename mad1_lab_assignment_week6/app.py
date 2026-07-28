from flask import Flask, request
from flask_restful import Resource, Api
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

api = Api(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///api_database.sqlite3'
db = SQLAlchemy(app)

# ---------------------------------------MODELS--------------------------------------

class Course(db.Model):
    course_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    course_name = db.Column(db.String, nullable = False)
    course_code = db.Column(db.String, unique = True, nullable = False)
    course_description = db.Column(db.String)

class Student(db.Model):
    student_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    roll_number = db.Column(db.String, unique = True, nullable = False)
    first_name = db.Column(db.String, nullable = False)
    last_name = db.Column(db.String)

class Enrollment(db.Model):
    enrollment_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'), nullable = False) 
    course_id  = db.Column(db.Integer, db.ForeignKey('course.course_id'), nullable = False) 

# ----------------------------------------APIs-----------------------------------------

class CourseAPI(Resource):
    def get(self, course_id):
        try:
            course = Course.query.filter_by(course_id=course_id).first()
            if course:
                return {
                    'course_id': course.course_id,
                    'course_name': course.course_name,
                    'course_code': course.course_code,
                    'course_description': course.course_description
                }, 200
            else:
                return {
                    'message': 'Course not found'
                }, 404
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500
    
    def put(self, course_id):

        course = Course.query.filter_by(course_id=course_id).first()
        if not course:
            return {
                'message': 'Course not found'
            }, 404
        
        
        data = request.get_json()
        course_name = data.get('course_name')
        course_code = data.get('course_code')
        course_description = data.get('course_description')

        if not course_name:
            return {
                "error_code": "COURSE001",
                "error_message": "Course Name is required"
            }, 400
        if not course_code:
            return {
                "error_code": "COURSE002",
                "error_message": "Course Code is required"
            }, 400
        
        try:  
            course.course_name = course_name
            course.course_code = course_code
            course.course_description = course_description
            db.session.commit()
            return {
                'course_id': course.course_id,
                'course_name': course.course_name,
                'course_code': course.course_code,
                'course_description': course.course_description
            }, 200
        
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500

            
    def delete(self, course_id):
        course = Course.query.filter_by(course_id=course_id).first()
        if not course:
            return {
                'message':'Course not found'
            }, 404
        try:
            db.session.delete(course)
            db.session.commit()
            return {
                'message': 'Successfully Deleted'
            }, 200
        except Exception as e:
            print(e)
            return {
                'message': 'Intenal Server Error'
            }, 500


class CourseList(Resource):
    def post(self):
        try:
            data = request.get_json()

            c_name = data.get('course_name')
            c_code = data.get('course_code')
            c_desc = data.get('course_description')


            if not c_code:
                return {
                    "error_code": "COURSE002",
                    "error_message": "Course Code is required"
                }, 400

            if not c_name:
                return {
                    "error_code": "COURSE001",
                    "error_message": "Course Name is required"
                }, 400

            
            course = Course.query.filter_by(course_code=c_code).first()
            if course :
                return {
                    'message': 'course_code already exist'
                }, 409

            new_c = Course(
                course_name = c_name,
                course_code = c_code,
                course_description = c_desc
            )
            db.session.add(new_c)
            db.session.commit()

            return {
                "course_id": new_c.course_id,
                "course_name": new_c.course_name,
                "course_code": new_c.course_code,
                "course_description": new_c.course_description
            }, 201
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500


class StudentAPI(Resource):
    def get(self, student_id):
        try:
            std = Student.query.filter_by(student_id=student_id).first()
            if not std:
                return {
                    'message': 'Student not found'
                }, 404
            return {
                "student_id": std.student_id,
                "first_name": std.first_name,
                "last_name": std.last_name,
                "roll_number": std.roll_number
            }, 200
        except Exception as e:
            print(e)
            return {
                'message': 'Internal server error'
            }, 500
        
    def put(self, student_id):

        student = Student.query.filter_by(student_id=student_id).first()
        if not student:
            return {
                'message': 'Student not found'
            }, 404
        
        
        data = request.get_json()
        f_name = data.get('first_name')
        l_name = data.get('last_name')
        roll_n = data.get('roll_number')

        if not f_name:
            return {
                "error_code": "STUDENT002",
                "error_message": "First Name is required"
            }, 400
        if not roll_n:
            return {
                "error_code": "STUDENT001",
                "error_message": "Roll Number is required"
            }, 400
        
        try:  
            student.first_name = f_name
            student.last_name = l_name
            student.roll_number = roll_n
            db.session.commit()
            return {
                "student_id": student.student_id,
                "first_name": student.first_name,
                "last_name": student.last_name,
                "roll_number": student.roll_number
            }, 200
        
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500

    def delete(self, student_id):
        try:
            std = Student.query.filter_by(student_id=student_id).first()
            if not std:
                return {
                    'message': 'Student not found'
                }, 404  

            db.session.delete(std)
            db.session.commit()
            return {
                'message': 'Successfully Deleted'
            }, 200
        
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500
              

class StudentList(Resource):
    def post(self):
        try:
            data = request.get_json()

            f_name = data.get('first_name')
            l_name = data.get('last_name')
            roll_n = data.get('roll_number')


            if not roll_n:
                return {
                    "error_code": "STUDENT001",
                    "error_message": "Roll Number is required"
                }, 400

            if not f_name:
                return {
                    "error_code": "STUDENT002",
                    "error_message": "First Name is required"
                }, 400

            
            student = Student.query.filter_by(roll_number=roll_n).first()
            if student :
                return {
                    'message': 'Student already exist'
                }, 409

            new_s = Student(
                first_name = f_name,
                last_name = l_name,
                roll_number = roll_n
            )
            db.session.add(new_s)
            db.session.commit()

            return {
                "student_id": new_s.student_id,
                "first_name": new_s.first_name,
                "last_name": new_s.last_name,
                "roll_number": new_s.roll_number
            }, 201
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500


class EnrollmentAPI(Resource):
    def get(self, student_id):
        try:
            student = Student.query.get(student_id)
            if not student:
                return {
                    "error_code": "ENROLLMENT002",
                    "error_message": "Student does not exist"
                }, 400
            enroll = Enrollment.query.filter_by(student_id=student_id).all()

            if not enroll:
                return {
                    'message': 'Student is not enrolled in any course'
                }, 404
            er = []
            for e in enroll:
                er.append(
                    {
                        "enrollment_id": e.enrollment_id,
                        "student_id": e.student_id,
                        "course_id": e.course_id
                    }
                )
            return er, 200
        except Exception as e:
            print(e)
            return {
                'message': 'Internal Server Error'
            }, 500
        
    def post(self, student_id):
        try:
            data = request.get_json()

            course_id = data.get("course_id")

            if not course_id:
                return {
                    "error_code": "ENROLLMENT001",
                    "error_message": "Course does not exist"
                }, 400

            student = Student.query.filter_by(student_id=student_id).first()
            if not student:
                return {
                    "message": "Student not found"
                }, 404

            course = Course.query.filter_by(course_id=course_id).first()
            if not course:
                return {
                    "error_code": "ENROLLMENT001",
                    "error_message": "Course does not exist"
                }, 400

            enrollment = Enrollment(
                student_id=student_id,
                course_id=course_id
            )

            db.session.add(enrollment)
            db.session.commit()

            return {
                "enrollment_id": enrollment.enrollment_id,
                "student_id": enrollment.student_id,
                "course_id": enrollment.course_id
            }, 201

        except Exception as e:
            print(e)
            return {
                "message": "Internal Server Error"
            }, 500

        
class EnrollmentDelete(Resource):
    def delete(self, student_id, course_id):
        try:
            student = Student.query.filter_by(student_id=student_id).first()
            if not student:
                return {
                    "error_code": "ENROLLMENT002",
                    "error_message": "Student does not exist."
                }, 400

            course = Course.query.filter_by(course_id=course_id).first()
            if not course:
                return {
                    "error_code": "ENROLLMENT001",
                    "error_message": "Course does not exist"
                }, 400

            enroll = Enrollment.query.filter_by(
                student_id=student_id,
                course_id=course_id
            ).first()

            if not enroll:
                return {
                    "message": "Enrollment for the student not found"
                }, 404

            db.session.delete(enroll)
            db.session.commit()

            return {
                "message": "Successfully deleted"
            }, 200

        except Exception as e:
            print(e)
            return {
                "message": "Internal Server Error"
            }, 500

api.add_resource(CourseAPI, '/api/course/<int:course_id>')
api.add_resource(CourseList, '/api/course/')
api.add_resource(StudentAPI, '/api/student/<int:student_id>')
api.add_resource(StudentList, '/api/student/')
api.add_resource(EnrollmentAPI, '/api/student/<int:student_id>/course')
api.add_resource(EnrollmentDelete, '/api/student/<int:student_id>/course/<int:course_id>')

if __name__=='__main__':
    app.run(debug=True)


