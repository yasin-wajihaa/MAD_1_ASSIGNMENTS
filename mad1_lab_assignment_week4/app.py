from flask import Flask, render_template, request
import csv
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route('/', methods = ['GET', 'POST'])
def index():

    if request.method == 'GET':
        return render_template ('index.html')
    
    elif request.method == 'POST':
        # if student id is selected 
        if request.form['ID'] == 'student_id':
            roll = request.form['id_value']

            L = []
            data='data.csv'
            with open(data) as f:
                read_csv = csv.DictReader(f, skipinitialspace = True)
                for line in read_csv:
                    if line['Student id'] == roll:
                        L.append(line)
            if not L:
                return render_template ("error.html")
            
            else:
                return render_template("s.html", L=L, total_marks_data=sum(int(line['Marks']) for line in L))
            
        #if course id is selected
        else:
            course = request.form['id_value']

            L = []
            data='data.csv'
            with open(data) as f:
                read_csv = csv.DictReader(f, skipinitialspace=True)
                for line in read_csv :
                    if line['Course id'] == course:
                        L.append(line)

            if not L:
                return render_template ("error.html")             
            else:
                summation = sum(int(line['Marks']) for line in L) 
                avg_marks = summation / len(L)
                max_marks = max(int(line['Marks']) for line in L)

                # the chart
                marks_list = [int(line['Marks']) for line in L]

                plt.hist(marks_list, bins=10, edgecolor='black')
                plt.xlabel('Marks')
                plt.ylabel('Frequency')
                plt.title('Marks Distribution')
                plt.savefig('static/histogram.png')
                plt.close()


                return render_template('c.html', L=L, avg=avg_marks, max=max_marks)
                
    else:
        return render_template ("error.html")

if __name__== '__main__':
    app.run(debug=True)
