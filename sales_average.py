def calculate_average(sales):
    if not sales:
        return 0
    return round(sum(sales) / len(sales), 2)


def calculate_max_sales(sales):
    if not sales:
        return 0
    return max(sales)