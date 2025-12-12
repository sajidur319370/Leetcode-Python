class Solution:
    def intToRoman(self, num: int) -> str:
        sym_val = {"M": 1000, "CM": 900, "D": 500, "CD": 400,
                   "C": 100, "XC": 90, "L": 50, "XL": 40, "X": 10,
                   "IX": 9, "V": 5, "IV": 4, "I": 1, }
        roman = ""
        for symbol, val in sym_val.items():
            if num // val:
                count = num // val
                roman += (symbol * count)
                num = num % val

        return roman


sn = Solution()
print(sn.intToRoman(5679))
print(sn.intToRoman(3))
print(sn.intToRoman(4))
