import statistics

#На входе список чисел(любых)
#На выходе статистика в виде словоря
def calc_stats(list_of_numbers: list[int]) -> dict:
    return {
        'min': min(list_of_numbers),
        'q1': statistics.quantiles(list_of_numbers, n=4)[0],
        'median': statistics.median(list_of_numbers),
        'q3': statistics.quantiles(list_of_numbers, n=4)[2],
        'max': max(list_of_numbers),
        'mean': round(statistics.mean(list_of_numbers), 2),
    }
