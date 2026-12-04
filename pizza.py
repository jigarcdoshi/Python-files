def make_pizza(size, *toppings):
    print(f"Making a {size}-inch Pizza with following toppings ")
    for topping in toppings:
        print(f"   -{topping}")
    