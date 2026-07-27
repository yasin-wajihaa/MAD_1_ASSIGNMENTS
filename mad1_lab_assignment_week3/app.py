from jinja2 import Template
import csv
import sys
import matplotlib.pyplot as plt

error_html = """
<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Error</title>
    </head>
    <body>
        <h1>Wrong Inputs</h1>
        <p>Something went wrong</p>
    </body>
</html>
"""

def main():
    if len(sys.argv) != 3:
        with open('output.html', 'w') as html_file:
            html_file.write(error_html)
        return 
    
    else:

        if sys.argv[1] == '-s':

            # Read the template file content into variable
            with open('s_template.html') as template_file:
                TEMPLATE = template_file.read()
            
            # Render the template using jinja2
            L = []
            data = 'data.csv'
            with open(data) as f:
                read_csv = csv.DictReader(f, skipinitialspace=True)
                for line in read_csv :
                    if line['Student id'] == sys.argv[2]:
                        L.append(line)

            if not L:
                with open('output.html', 'w') as html_file:
                    html_file.write(error_html)
                return
            else:          
                template = Template(TEMPLATE)
                content = template.render (L=L, 
                                        total_marks = sum(int(line['Marks']) for line in L)
                        )
            


        elif sys.argv[1] == '-c':

            # Read template file content into variable
            with open('c_template.html') as template_file:
                TEMPLATE = template_file.read()

            # Render the template using jinja2
            L = []
            data = 'data.csv'
            with open(data) as f:
                read_csv = csv.DictReader(f, skipinitialspace=True)
                for line in read_csv :
                    if line['Course id'] == sys.argv[2]:
                        L.append(line)

            if not L:
                with open('output.html', 'w') as html_file:
                    html_file.write(error_html)
                return
            else:   
                summation = sum(int(line['Marks']) for line in L) 
                avg_marks = summation / len(L)
                max_marks = max(int(line['Marks']) for line in L)

                template = Template(TEMPLATE)
                content = template.render(L=L,
                                        avg=avg_marks,
                                        max=max_marks)
                
                marks_list = [int(line['Marks']) for line in L]

                plt.hist(marks_list, bins=10, edgecolor='black')
                plt.xlabel('Marks')
                plt.ylabel('Frequency')
                plt.title('Marks Distribution')
                plt.savefig('histogram.png')
                plt.close()

        else:
            with open('output.html', 'w') as html_file:
                html_file.write(error_html)
            return

        # Save the rendered html document
        with open('output.html', 'w') as html_file:
            html_file.write(content)


if __name__ == "__main__":
    #execute only if run as a script.
    main()
