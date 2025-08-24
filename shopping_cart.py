def shopping():

    shopping_cart = {}
    customer_cart = {}

    while True:
        user_input = input("Do you want to add a product? (yes/no): ").lower()
        if user_input != 'yes':
            break

        product_name = input("Enter product name: ").lower()


        while True:
            product_price_str = input("Enter product price: ")
            try:

                product_price = float(product_price_str)

                shopping_cart[product_name] = product_price
                break
            except ValueError:
                print("Invalid price. Please enter a number.")

        print("\nYour current shopping cart:")

        for product, price in shopping_cart.items():
            print(f"- {product.capitalize()}: ${price:.2f}")

    print("\nFinal shopping cart:", shopping_cart)

    while True:
        buy_input = input("Do you want to buy a product? (yes/no): ").lower()
        if buy_input != 'yes':
            break

        print("\nYour current shopping cart:")
        for product, price in shopping_cart.items():
            print(f"- {product.capitalize()}: ${price:.2f}")

        customer_input = input("please name your product: ").lower()
        if customer_input in shopping_cart:
            customer_cart[customer_input] = shopping_cart[customer_input]
            print("Item added to your cart.")
        else:
            print("Item not available.")


        print("Your cart:", customer_cart)

    if customer_cart:
        print("\n Final Customer Cart:")
        total_price = 0
        for product, price in customer_cart.items():
            print(f"- {product.capitalize()}: ${price:.2f}")
            total_price += price

        print(f"\nTotal price: ${total_price:.2f}")
        print(" Please pay online.")
    else:
        print("\nNo products were purchased.")
shopping()