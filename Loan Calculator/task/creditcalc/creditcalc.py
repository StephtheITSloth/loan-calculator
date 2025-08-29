# write your code here
import argparse
import math
import sys

parser =  argparse.ArgumentParser(description="loan calculator")
parser.add_argument("--principal")
parser.add_argument("--payment")
parser.add_argument("--periods")
parser.add_argument("--interest")
parser.add_argument("--type")

args = parser.parse_args()


if args.type is None or (args.type != "annuity" and args.type != "diff"):
    print('Incorrect parameters')
    sys.exit()

if args.payment is not None and args.type == "diff":
    print('Incorrect parameters')
    sys.exit()

if args.interest is None:
    print("Incorrect parameters")
    sys.exit()

num_args = len(sys.argv)
if num_args <= 4:
    print("Incorrect parameters")
    sys.exit()

if args.type == "diff":
    if float(args.principal) < 0 or float(args.periods) < 0 or float(args.interest) < 0:
        print("Incorrect parameters")
        sys.exit()
    i = float(args.interest) / (12 * 100)
    p = int(args.principal)
    n = int(args.periods)
    sum_of_payment = 0
    for m in range(1, n + 1):
        x = p * (m - 1)
        y = x / n
        monthly_payment = math.ceil((p/n) + i * (p - y))
        sum_of_payment += monthly_payment
        print(f'Month {m}: payment is {monthly_payment}')

    overpayment = sum_of_payment - p
    print(f'Overpayment = {overpayment}')


if args.type == "annuity":

    if args.principal is None:
        if float(args.periods) < 0 or float(args.interest) < 0 or int(args.payment) < 0:
            print("Incorrect parameters")
            sys.exit()
        payment = int(args.payment)
        nominal_interest = float(args.interest) / (12 * 100)
    #principal = annuity / ((i * (1 + i) ** n) / ((1 + i) ** n - 1))
        x = nominal_interest * (1 + nominal_interest) ** int(args.periods)
        y = (1 + nominal_interest) ** int(args.periods) - 1
        principal = math.floor(float(args.payment) / (x / y))
        print(f'Your loan principal = {principal}!')
        overpayment = (int(args.periods) * payment) - int(principal)
        print(f'Overpayment = {overpayment}')

    elif args.periods is None:
        if float(args.principal) < 0 or float(args.interest) < 0 or int(args.payment) < 0:
            print("Incorrect parameters")
            sys.exit()
        nominal_interest = float(args.interest) / (12 * 100)
        x = int(args.payment)/ (int(args.payment) - nominal_interest * int(args.principal))
        base = 1 + nominal_interest
        num_months = math.log(x, base)
        year = int(num_months // 12)
        month = math.ceil(num_months % 12)

        if year != 0 and month != 0:
            if month == 12:
                print(f'It will take {year + 1} years to repay this loan!')
            else:
                print(f'It will take {year} year and {month} months to repay this loan!')
        elif year == 0 and month != 0:
            print(f'It will take {month} months to repay this loan!')
        elif year != 0 and month == 0:
            print(f'It will take {year} years to repay this loan!')

        period_in_month = (12 * year) + month
        overpayment = (int(args.payment) * period_in_month) - int(args.principal)
        print(f'Overpayment = {overpayment}')

    elif args.payment is None:
        if float(args.principal) < 0 or float(args.periods) < 0 or float(args.interest) < 0:
            print("Incorrect parameters")
            sys.exit()
        nominal_interest = float(args.interest) / (12 * 100)
        x = nominal_interest * (1 + nominal_interest) ** int(args.periods)
        y = (1 + nominal_interest) ** int(args.periods) - 1
        payment = math.ceil(int(args.principal) * (x / y))
        print(f'Your monthly payment = {payment}!')
        overpayment = (int(args.periods) * payment) - int(args.principal)
        print(f'Overpayment = {overpayment}')
