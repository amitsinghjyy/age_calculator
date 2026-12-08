from datetime import datetime
from datetime import date
from dateutil.relativedelta import relativedelta

def age_calculator():
    print("This program will calculate your age by taking your date of birth:\n**************")
    try:
        dob=input("Enter DOB in this format(dd-mm-yyyy) :")
        valid_date=datetime.strptime(dob,"%d-%m-%Y").date()
        today_date=date.today()
        diff=relativedelta(today_date,valid_date)
        

        print(f"Your age is : {diff.years} years and {diff.months} months and {diff.days} days!")
    except ValueError:
        print("Please enter valid date!")
    finally:
        print("Thank you for using this program!")

age_calculator()