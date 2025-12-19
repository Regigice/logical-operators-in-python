#logical operators = evaluate multiple conditions ( or, and, not)
#                    or = atleast one condition must be True
#                    and = both conditions must be True
#                    not = inverts the condition(not False, Not True)


temp = 20

is_sunny = False

if temp >= 28 and is_sunny:
    print("it is hot outside")
    print("it is sunny")
elif temp <=0 and is_sunny:
    print("it is cold outside")
elif temp > 28  > 0 and is_sunny:
    print("it is warm outside")
if temp >= 28 and not  is_sunny:
    print("it is hot outside")
    print("it is sunny")
elif temp <=0 and not  is_sunny:
    print("it is cold outside")
elif temp > 28  > 0 and not is_sunny:
    print("it is warm outside")

