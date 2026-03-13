import math

# Flat Rate EMI Calculation
def flat_emi(P, rate, months):

    years = months / 12

    total_interest = P * (rate / 100) * years
    total_payment = P + total_interest
    emi = total_payment / months

    return {
        "emi": round(emi, 2),
        "interest": round(total_interest, 2),
        "total": round(total_payment, 2)
    }


# Reducing Balance EMI Calculation
def reducing_emi(P, rate, months):

    r = rate / (12 * 100)

    emi = P * r * (1+r)**months / ((1+r)**months - 1)

    total_payment = emi * months
    interest = total_payment - P

    return {
        "emi": round(emi, 2),
        "interest": round(interest, 2),
        "total": round(total_payment, 2)
    }


# Amortization Schedule
def amortization_schedule(P, rate, months):

    r = rate / (12 * 100)

    emi = P * r * (1+r)**months / ((1+r)**months - 1)

    balance = P
    schedule = []

    for month in range(1, months + 1):

        interest = balance * r
        principal = emi - interest
        balance = balance - principal

        if balance < 0:
            balance = 0

        schedule.append({
            "month": month,
            "emi": round(emi, 2),
            "principal": round(principal, 2),
            "interest": round(interest, 2),
            "balance": round(balance, 2)
        })

    return schedule