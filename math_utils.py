def calculate_compound_interest(
    principal: float,
    annual_rate: float,
    years: float,
    compounding_per_year: int = 1,
    ):
    rate = annual_rate / 100
    amount = principal * ((1 + rate / compounding_per_year) ** (compounding_per_year * years))
    interest = amount - principal
    return {
        "final_amount": round(amount, 2),
        "total_interest": round(interest, 2),
    }
