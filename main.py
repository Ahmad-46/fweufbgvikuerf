class IntegerToRoman:
    def __init__(self, number):
        self.number = number
        self.roman_numerals = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]

    def convert(self):
        result = ''
        num = self.number
        for value, symbol in self.roman_numerals:
            while num >= value:
                result += symbol
                num -= value
        return result

# Example usage
number = int(input("Enter an integer (1 - 3999): "))
if 1 <= number <= 3999:
    converter = IntegerToRoman(number)
    roman = converter.convert()
    print(f"The Roman numeral of {number} is {roman}")
else:
    print("Please enter a number between 1 and 3999.")
