salary = int(input("Enter salary amount: "))
if not 2000 < salary < 10000:
    raise ValueError("Not a valid salary")
#if i put right salary under the amount then print if i put wrong salary then get error and print raise statement