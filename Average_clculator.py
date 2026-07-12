number = []
while True:
    value = input("Enter a number(or done):")
    
    if value.lower() == "done":
        break
    number.append(int(value))
average = sum(number) / len (number)
print("Average:", average)