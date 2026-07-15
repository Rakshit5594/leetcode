def reverse(self, x: int) -> int:
        number = []
        string = str(x)

        sign = -1 if x < 0 else 1

        for char in string:
                if char.isdigit():
                        number.append(char)
        reversed_number = int("".join(reversed(number))) * sign

        if reversed_number < -2**31 or reversed_number > 2**31 - 1:
                return 0
        return reversed_number

print(reverse(0,-123))                