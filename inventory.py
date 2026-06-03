# ========Imported modules==========
from tabulate import tabulate


# ========The beginning of the class==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        """
        In this function, you must initialise the following attributes:
            ● country,
            ● code,
            ● product,
            ● cost, and
            ● quantity.
        """
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        """
        Add the code to return the cost of the shoe in this method.
        """
        return self.cost

    def get_quantity(self):
        """
        Add the code to return the quantity of the shoes.
        """
        return self.quantity

    def __str__(self):
        """
        Add a code to returns a string representation of a class.
        """
        return (f"Shoe(country={self.country}, code={self.code}, "
                f"product={self.product}, cost={self.cost}, "
                f"quantity={self.quantity})")


# =============Shoe list===========
"""
The list will be used to store a list of objects of shoes.
"""
shoe_list = []


# ==========Functions outside the class==============
def read_shoes_data():
    """
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this
    data and append this object into the shoes list. One line in this file
    represents data to create one object of shoes. You must use the
    try-except in this function for error handling. Remember to skip the
    first line using your code.
    """
    try:
        # Open the file inventory.txt in read mode
        with open("inventory.txt", "r", encoding="utf-8") as file:
            next(file)  # Skip the first line (header)
            # Read data from the file and split it into lines
            for line in file:
                new_line = line.strip()
                if not new_line:
                    continue

                # Split each line into components
                (
                    country,
                    code,
                    product,
                    cost,
                    quantity
                ) = new_line.split(",")
                shoe_object = Shoe(
                    country, code, product, float(cost), int(quantity)
                )
                shoe_list.append(shoe_object)
    except FileNotFoundError:
        print("Error: inventory.txt file not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


def capture_shoes():
    """
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.
    """
    try:
        # Get shoe details from the user
        country = input("Enter the country of the shoe: ")
        code = input("Enter the code of the shoe: ")
        product = input("Enter the product name of the shoe: ")
        cost = float(input("Enter the cost of the shoe: "))
        quantity = int(input("Enter the quantity of the shoe: "))

        # Create the shoe object and append it to the shoe list.
        shoe_details = Shoe(country, code, product, cost, quantity)
        shoe_list.append(shoe_details)

        # Add the shoe details to the inventory.txt file.
        if float(cost).is_integer():
            cost_str = str(int(cost))
        else:
            cost_str = str(cost)

        with open("inventory.txt", "a+", encoding="utf-8") as file:
            file.seek(0)
            existing_content = file.read()
            file.seek(0, 2)

            # Only add a separator newline if the file doesn't already end
            # with one, then write exactly one newline for this record.
            if existing_content and not existing_content.endswith("\n"):
                file.write("\n")

            file.write(
                f"{country},{code},{product},{cost_str},{quantity}\n"
            )

            print("\nShoe info captured and added to inventory.txt "
                  "successfully.")
            print(shoe_details)
    except ValueError:
        print("Invalid input. Please enter the correct data type.")
        return
    except Exception as e:
        print(f"An error occurred: {e}")
        return


def view_all():
    """
    This function will iterate over the shoes list and
    print the details of the shoes returned from the __str__
    function. Optional: you can organise your data in a table format
    by using Python’s tabulate module.
    """
    # Empty list to hold the shoe data for tabulate
    table_data = []

    # Iterate over the shoe list and prepare the data in a table format
    for shoe in shoe_list:
        table_data.append([
            shoe.country,
            shoe.code,
            shoe.product,
            shoe.cost,
            shoe.quantity
        ])

    # Make the table header
    headers = ["Country", "Code", "Product", "Cost", "Quantity"]
    # Print the table using tabulate
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


def re_stock():
    """
    This function will find the shoe object with the lowest quantity,
    which is the shoes that need to be re-stocked. Ask the user if they
    want to add this quantity of shoes and then update it.
    This quantity should be updated on the file for this shoe.
    """
    if not shoe_list:
        print("No shoes available to restock.")
        return

    # Find and display the shoe with the lowest quantity.
    lowest_quantity_shoe = min(shoe_list, key=lambda shoe: shoe.quantity)
    print(f"\nThe shoe with the lowest quantity is: "
          f"{lowest_quantity_shoe}\n")

    try:
        # Ask the user if they want to restock the shoes.
        user_input = int(input("""\nDo you want to restock this shoe?
                        1. Yes
                        2. No
                        Enter your choice (1 or 2): """))
        if user_input == 2:
            print("No restocking of the shoe will be done.")
            return
        if user_input != 1:
            print("Invalid input. Please enter 1 or 2.")
            return

        # Ask the user for the quantity to restock.
        restock_quantity = int(input("Enter the quantity to restock: "))
    except ValueError:
        print("Invalid input. Please enter numeric values only.")
        return

    if restock_quantity < 0:
        print("Invalid input. Quantity cannot be negative.")
        return

    # Update the quantity of the shoe.
    lowest_quantity_shoe.quantity += restock_quantity
    print(f"\nThe shoe has been restocked. "
          f"Updated shoe details: {lowest_quantity_shoe}\n")

    # Rewrite the full inventory so the file stays the source of truth.
    lines = ["Country,Code,Product,Cost,Quantity"]
    for shoe in shoe_list:
        cost = shoe.cost

        # Format the cost to remove the decimal point if it's an integer.
        if float(cost).is_integer():
            cost_str = str(int(cost))
        else:
            cost_str = str(cost)
        lines.append(
            f"{shoe.country},{shoe.code},{shoe.product},"
            f"{cost_str},{shoe.quantity}"
        )

    # Write the updated shoe list back to the inventory.txt file.
    with open("inventory.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(lines))


def search_shoe():
    """
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    """
    try:
        # Get the shoe code from the user
        shoe_code = input("Enter the shoe code to search: ")

        # Assign None value to shoe_found to check if the shoe is found or not
        shoe_found = None

        # Iterate to find the shoe with the given code
        for shoe in shoe_list:

            if shoe.code == shoe_code:
                shoe_found = shoe
                print(f"\nShoe found: {shoe_found}\n")
                break

        # If shoe is not found, print a message
        if not shoe_found:
            print("\nShoe with the given code is not found.\n")

    except FileNotFoundError:
        print("Error: File not found.")


def value_per_item():
    """
    This function will calculate the total value for each item.
    Please keep the formula for value in mind: value = cost * quantity.
    Print this information on the console for all the shoes.
    """
    # Iterate over the shoe list and calculate the value for each shoe
    for shoe in shoe_list:
        value = int(shoe.get_cost() * shoe.get_quantity())
        print(f"\nThe value of the shoe item is: R{value}\n")


def highest_qty():
    """
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.
    """
    try:
        # Find the shoe with the highest quantity.
        highest_quantity_shoe = max(shoe_list, key=lambda shoe: shoe.quantity)
        print(f"\nThe shoe with the highest quantity is: "
              f"{highest_quantity_shoe}\n")
    except ValueError:
        print("Invalid input. Please enter the correct data type.")
        return
    except Exception as e:
        print(f"An error occurred: {e}")
        return


# ==========Main Menu=============
"""
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
"""

# Read the shoe data from the file and populate the shoe list
read_shoes_data()

print("\n===== Welcome to the Shoe Inventory Management System! =====\n")
while True:
    menu_choice = input(
        """\nPlease select an option from the menu below:
        1. Capture shoes
        2. View all
        3. Restock shoes
        4. Search shoe
        5. Value per item
        6. Highest quantity
        7. Exit
        Enter your choice (1-7): """
    )

    if menu_choice == "1":
        capture_shoes()
    elif menu_choice == "2":
        view_all()
    elif menu_choice == "3":
        view_all()
        re_stock()
    elif menu_choice == "4":
        search_shoe()
    elif menu_choice == "5":
        value_per_item()
    elif menu_choice == "6":
        highest_qty()
    elif menu_choice == "7":
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 7.")
        continue

# ==========End of the program=========
