def calculate_price(price,discount=0):
    try:
        price=float(price)
        discount=float(discount)
    except ValueError:
        return "Error: Please enter valid numbers for price and discount."
    final=price*(1-discount/100)
    return final
    
while True:
    x=input("price:")
    y=(input("discount % or press Enter to skip:"))
    
    if y!="":
        print(f"final price = {calculate_price(x,y)}")
    else:
        print(f"final price = {calculate_price(x)}")
    again=input("do you want to calculate again?(yes or no)")
    if again!='yes':
        print("end")
        break