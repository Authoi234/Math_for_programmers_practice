# problem 1
def findLeapYear(year):
    if((year%4 == 0 and year % 100!=0) or (year%400 == 0)):
        return True
    else: return False

print(findLeapYear(2024))
print(findLeapYear(1900))
print(findLeapYear(2000))

# problem 2
is_member = False
has_coupon = True
total_bill = 2500

discount = True if (has_coupon or is_member) and total_bill >= 2000 else False
print(discount)