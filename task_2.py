import re


def generator_numbers(text: str):
    pattern = r'\b\d+(\.\d+)?\b' # \b - знаходимо Окреме "слово" abc444 != 444, \d+ - одна або більше цифр, (\.\d+)? - знаходимо числа з точкою 

    iterator = re.finditer(pattern, text)

    for match in iterator:
        yield float(match.group(0))

def sum_profit(text: str, func: callable):
    numbers_generator = func(text)
    return sum(numbers_generator)
    
