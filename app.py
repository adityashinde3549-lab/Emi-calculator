from flask import Flask, render_template, request, send_file
from emi_calculation import flat_emi, reducing_emi, amortization_schedule
import pandas as pd

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():

    loan = float(request.form['loan'])
    rate = float(request.form['rate'])
    tenure = int(request.form['tenure'])
    tenure_type = request.form['tenure_type']

    # Convert tenure to months
    if tenure_type == "years":
        months = tenure * 12
    else:
        months = tenure

    flat_result = flat_emi(loan, rate, months)
    reducing_result = reducing_emi(loan, rate, months)

    schedule = amortization_schedule(loan, rate, months)

    return render_template(
        'result.html',
        flat_result=flat_result,
        reducing_result=reducing_result,
        schedule=schedule,
        loan=loan,
        rate=rate,
        months=months
    )


@app.route('/download')
def download():

    loan = float(request.args.get('loan'))
    rate = float(request.args.get('rate'))
    months = int(request.args.get('months'))

    schedule = amortization_schedule(loan, rate, months)

    df = pd.DataFrame(schedule)

    file_path = "emi_schedule.xlsx"

    df.to_excel(file_path, index=False, engine='openpyxl')

    return send_file(
        file_path,
        as_attachment=True,
        download_name="emi_schedule.xlsx"
    )

if __name__ == "__main__":
    app.run(debug=True)