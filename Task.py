
import csv
import os
from datetime import datetime


class Ticket:
    def __init__(self, category_title, category_description, topup_id, topup_title, 
                 topup_description, topup_price_in_pence, topup_entitlement_type,
                 topup_entitlement_unit, topup_entitlement_value, topup_entitlement_quantity,
                 topup_passenger_class_name, topup_passenger_class_quantity):
        
        self.category_title = category_title
        # Store the category description
        self.category_description = category_description
        # Store unique ID for this specific ticket type
        self.topup_id = topup_id
        self.topup_title = topup_title
        # Store detailed description of what this ticket allows
        self.topup_description = topup_description
        self.topup_price_in_pence = int(topup_price_in_pence) if topup_price_in_pence else 0
        self.topup_entitlement_type = topup_entitlement_type
        self.topup_entitlement_unit = topup_entitlement_unit
        self.topup_entitlement_value = topup_entitlement_value
        self.topup_entitlement_quantity = topup_entitlement_quantity
        self.topup_passenger_class_name = topup_passenger_class_name
        self.topup_passenger_class_quantity = topup_passenger_class_quantity
    
    def get_price_in_pounds(self):
        return f"£{self.topup_price_in_pence / 100:.2f}"
    
    def display_info(self):
        # Create a formatted string showing all important ticket details
        info = f"\n{'='*60}\n"
        info += f"Ticket: {self.topup_title}\n"
        # Add a separator line
        info += f"{'-'*60}\n"
        info += f"Category: {self.category_title}\n"
        # Show the description of what you get with this ticket
        info += f"Description: {self.topup_description}\n"
        info += f"Price: {self.get_price_in_pounds()}\n"
        info += f"Type: {self.topup_entitlement_type}\n"
        
        # Only show duration if the unit field has data
        if self.topup_entitlement_unit:
            info += f"Duration: {self.topup_entitlement_value} {self.topup_entitlement_unit}\n"
        
        info += f"Number of trips: {self.topup_entitlement_quantity}\n"
        # Show what type of passenger can use this
        info += f"Passenger type: {self.topup_passenger_class_name}\n"
        # Show how many passengers can travel on this ticket
        info += f"Number of passengers: {self.topup_passenger_class_quantity}\n"
        # Add a closing separator
        info += f"{'='*60}\n"
        # Return the complete formatted string
        return info
    
    # This method returns ticket data as a dictionary - useful for saving to files
    def to_dict(self):
        # Create a dictionary with all ticket attributes
        return {
            'category_title': self.category_title,
            'category_description': self.category_description,
            'topup_id': self.topup_id,
            'topup_title': self.topup_title,
            'topup_description': self.topup_description,
            'topup_price_in_pence': self.topup_price_in_pence,
            'topup_entitlement_type': self.topup_entitlement_type,
            'topup_entitlement_unit': self.topup_entitlement_unit,
            'topup_entitlement_value': self.topup_entitlement_value,
            'topup_entitlement_quantity': self.topup_entitlement_quantity,
            'topup_passenger_class_name': self.topup_passenger_class_name,
            'topup_passenger_class_quantity': self.topup_passenger_class_quantity
        }


class TicketManager:
    def __init__(self, csv_filename):
        # Store the filename of our CSV data file
        self.csv_filename = csv_filename
        # Create an empty list to store all our Ticket objects
        self.tickets = []
        self.load_tickets_from_csv()
    
    def load_tickets_from_csv(self):
        try:
            with open(self.csv_filename, 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                
                # Loop through each row in the CSV file
                for row in csv_reader:
                    # Create a new Ticket object from this row's data
                    ticket = Ticket(
                        # Get the category title from this row
                        category_title=row['category_title'],
                        # Get the category description
                        category_description=row['category_description'],
                        # Get the unique topup ID
                        topup_id=row['topup_id'],
                        # Get the ticket title/name
                        topup_title=row['topup_title'],
                        # Get the ticket description
                        topup_description=row['topup_description'],
                        # Get the price in pence
                        topup_price_in_pence=row['topup_price_in_pence'],
                        # Get whether it's fixed or flexible
                        topup_entitlement_type=row['topup_entitlement_type'],
                        topup_entitlement_unit=row['topup_entitlement_unit'],
                        topup_entitlement_value=row['topup_entitlement_value'],
                        # Get how many trips are included
                        topup_entitlement_quantity=row['topup_entitlement_quantity'],
                        # Get the passenger class name
                        topup_passenger_class_name=row['topup_passenger_class_name'],
                        # Get how many passengers can use it
                        topup_passenger_class_quantity=row['topup_passenger_class_quantity']
                    )
                    # Add this new ticket object to our list of all tickets
                    self.tickets.append(ticket)
            
            print(f" Successfully loaded {len(self.tickets)} tickets from {self.csv_filename}")
        
        except FileNotFoundError:
            print(f" Error: The file '{self.csv_filename}' was not found.")
            print("  Please make sure the CSV file is in the same folder as this program.")
        
        except Exception as e:
            print(f" Error loading tickets: {e}")
            print("\nTrying to debug the issue...")
            try:
                with open(self.csv_filename, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    row = next(reader)
                    print(f"Columns found in file: {list(row.keys())[:5]}...")
            except:
                pass
    
    def get_all_categories(self):
        categories = set()
        
        # Loop through every ticket in our list
        for ticket in self.tickets:
            # Add this ticket's category to our set
            categories.add(ticket.category_title)
        
        return sorted(list(categories))
    
    def get_tickets_by_category(self, category_title):
        # Create an empty list to store matching tickets
        matching_tickets = []
        
        # Loop through all tickets
        for ticket in self.tickets:
            if ticket.category_title == category_title:
                matching_tickets.append(ticket)
        
        return matching_tickets
    
    # This method updates the price of a specific ticket
    def update_ticket_price(self, topup_id, new_price_in_pence):
        # Loop through all tickets
        for ticket in self.tickets:
            if ticket.topup_id == topup_id:
                ticket.topup_price_in_pence = new_price_in_pence
                # Return True to indicate success
                return True
        
        # If we didn't find a matching ticket, return False
        return False
    
    # This method saves all current ticket data back to the CSV file
    def save_tickets_to_csv(self):
        try:
            with open(self.csv_filename, 'w', encoding='utf-8', newline='') as file:
                fieldnames = ['category_title', 'category_description', 'topup_id', 
                            'topup_title', 'topup_description', 'topup_price_in_pence',
                            'topup_entitlement_type', 'topup_entitlement_unit', 
                            'topup_entitlement_value', 'topup_entitlement_quantity',
                            'topup_passenger_class_name', 'topup_passenger_class_quantity']
                
                writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter='\t')
                
                writer.writeheader()
                
                # Loop through each ticket
                for ticket in self.tickets:
                    # Convert ticket to dictionary and write it as a row
                    writer.writerow(ticket.to_dict())
            
            # Print success message
            print(" Ticket data saved successfully!")
            # Return True to indicate success
            return True
        
        except Exception as e:
            # Print error message with details
            print(f" Error saving tickets: {e}")
            # Return False to indicate failure
            return False


class Purchase:
    # Initialize a new purchase when created
    def __init__(self, ticket, quantity, customer_name):
        # Store which ticket was purchased
        self.ticket = ticket
        # Store how many of this ticket were purchased
        self.quantity = quantity
        self.customer_name = customer_name
        self.purchase_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.total_price = ticket.topup_price_in_pence * quantity
    
    def get_summary(self):
        # Create a formatted summary string
        summary = f"\n{'='*60}\n"
        # Add the purchase receipt header
        summary += "PURCHASE RECEIPT\n"
        # Add separator
        summary += f"{'-'*60}\n"
        # Show customer name
        summary += f"Customer: {self.customer_name}\n"
        # Show date and time of purchase
        summary += f"Date: {self.purchase_time}\n"
        # Add separator
        summary += f"{'-'*60}\n"
        # Show ticket name
        summary += f"Ticket: {self.ticket.topup_title}\n"
        # Show quantity purchased
        summary += f"Quantity: {self.quantity}\n"
        # Show price per ticket
        summary += f"Price per ticket: {self.ticket.get_price_in_pounds()}\n"
        # Show total price
        summary += f"TOTAL: £{self.total_price / 100:.2f}\n"
        # Add closing separator
        summary += f"{'='*60}\n"
        # Return the complete summary
        return summary


# This class manages saving purchases to a file
class PurchaseManager:
    # Initialize with a filename for storing purchases
    def __init__(self, filename="purchases.txt"):
        # Store the filename where we'll save purchases
        self.filename = filename
    
    # This method saves a purchase to the file
    def save_purchase(self, purchase):
        try:
            with open(self.filename, 'a', encoding='utf-8') as file:
                # Write a separator line
                file.write("\n" + "="*60 + "\n")
                # Write "NEW PURCHASE" header
                file.write("NEW PURCHASE\n")
                # Write another separator
                file.write("="*60 + "\n")
                # Write customer name
                file.write(f"Customer: {purchase.customer_name}\n")
                # Write purchase date and time
                file.write(f"Date: {purchase.purchase_time}\n")
                # Write ticket name
                file.write(f"Ticket: {purchase.ticket.topup_title}\n")
                # Write category
                file.write(f"Category: {purchase.ticket.category_title}\n")
                # Write quantity
                file.write(f"Quantity: {purchase.quantity}\n")
                # Write price per ticket
                file.write(f"Price per ticket: {purchase.ticket.get_price_in_pounds()}\n")
                # Write total price
                file.write(f"Total: £{purchase.total_price / 100:.2f}\n")
                # Write closing separator
                file.write("="*60 + "\n")
            
            # Return True to indicate success
            return True
        
        except Exception as e:
            print(f" Error saving purchase: {e}")
            # Return False to indicate failure
            return False



def get_valid_integer_input(prompt, min_value=None, max_value=None):
    # Keep looping until we get valid input
    while True:
        # Use a try block to catch invalid input
        try:
            user_input = input(prompt)
            value = int(user_input)
            
            if min_value is not None and value < min_value:
                print(f" Please enter a number at least {min_value}")
                continue
            
            if max_value is not None and value > max_value:
                print(f" Please enter a number no more than {max_value}")
                continue
            
            # If we get here, the input is valid, so return it
            return value
        
        # Catch the error if user enters something that's not a number
        except ValueError:
            # Show error message
            print(" Invalid input. Please enter a valid number.")


def display_menu(options):
    # Print a header for the menu
    print("\n" + "="*60)
    # Print "MENU" centered
    print("MENU".center(60))
    # Print separator
    print("="*60)
    
    # Loop through each option with its index number
    for i, option in enumerate(options, 1):
        # Print the number and the option text
        print(f"{i}. {option}")
    
    # Print a separator line
    print("-"*60)
    
    choice = get_valid_integer_input("Enter your choice: ", 1, len(options))
    # Return the choice
    return choice


# This function clears the console screen (makes output easier to read)
def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')



# This function displays all available ticket categories
def view_categories(ticket_manager):
    # Clear the screen for better readability
    clear_screen()
    # Print header
    print("\n" + "="*60)
    # Print title centered
    print("TICKET CATEGORIES".center(60))
    # Print separator
    print("="*60)
    
    # Get all unique categories from the ticket manager
    categories = ticket_manager.get_all_categories()
    
    # Loop through each category with its number
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")
    
    # Print separator
    print("="*60)


def view_tickets_in_category(ticket_manager):
    # Clear screen
    clear_screen()
    # Get all categories
    categories = ticket_manager.get_all_categories()
    
    # Check if there are any categories
    if not categories:
        # If no categories, print message and return
        print(" No categories available.")
        return
    
    # Print header
    print("\n" + "="*60)
    # Print title
    print("SELECT A CATEGORY".center(60))
    # Print separator
    print("="*60)
    
    # Show each category with a number
    for i, category in enumerate(categories, 1):
        # Print category number and name
        print(f"{i}. {category}")
    
    # Print separator
    print("-"*60)
    
    # Get user's category choice
    choice = get_valid_integer_input("Enter category number: ", 1, len(categories))
    
    selected_category = categories[choice - 1]
    
    tickets = ticket_manager.get_tickets_by_category(selected_category)
    
    # Clear screen to show tickets
    clear_screen()
    # Print header
    print("\n" + "="*60)
    # Print category name
    print(f"TICKETS IN: {selected_category}".center(60))
    # Print separator
    print("="*60)
    
    # Loop through each ticket with its number
    for i, ticket in enumerate(tickets, 1):
        # Print ticket number
        print(f"\n{i}. {ticket.topup_title}")
        # Print ticket price
        print(f"   Price: {ticket.get_price_in_pounds()}")
        # Print ticket type (fixed or flexible)
        print(f"   Type: {ticket.topup_entitlement_type}")
    
    # Print separator
    print("\n" + "="*60)
    
    print("\nEnter ticket number to see details, or 0 to go back")
    # Get user's choice
    ticket_choice = get_valid_integer_input("Choice: ", 0, len(tickets))
    
    if ticket_choice != 0:
        selected_ticket = tickets[ticket_choice - 1]
        # Clear screen
        clear_screen()
        # Display full ticket information
        print(selected_ticket.display_info())
        input("\nPress Enter to continue...")


# This function handles the ticket purchasing process
def purchase_ticket(ticket_manager, purchase_manager):
    # Clear screen
    clear_screen()
    # Get all categories
    categories = ticket_manager.get_all_categories()
    
    # Check if there are any categories
    if not categories:
        # If no categories, print message and return
        print(" No categories available.")
        # Wait for user to press Enter
        input("\nPress Enter to continue...")
        return
    
    # Print header
    print("\n" + "="*60)
    # Print title
    print("PURCHASE TICKET".center(60))
    # Print separator
    print("="*60)
    
    # Show each category
    for i, category in enumerate(categories, 1):
        # Print category with number
        print(f"{i}. {category}")
    
    # Print separator
    print("-"*60)
    
    # Get category choice from user
    category_choice = get_valid_integer_input("Select category: ", 1, len(categories))
    
    selected_category = categories[category_choice - 1]
    
    tickets = ticket_manager.get_tickets_by_category(selected_category)
    
    # Clear screen
    clear_screen()
    # Print header
    print("\n" + "="*60)
    # Print title with category name
    print(f"PURCHASE FROM: {selected_category}".center(60))
    # Print separator
    print("="*60)
    
    # Show each ticket in the category
    for i, ticket in enumerate(tickets, 1):
        # Print ticket number and name
        print(f"{i}. {ticket.topup_title} - {ticket.get_price_in_pounds()}")
    
    # Print separator
    print("-"*60)
    
    # Get ticket choice from user
    ticket_choice = get_valid_integer_input("Select ticket: ", 1, len(tickets))
    
    selected_ticket = tickets[ticket_choice - 1]
    
    # Show the selected ticket details
    print(selected_ticket.display_info())
    
    confirm = input("Do you want to purchase this ticket? (yes/no): ").lower()
    
    # Check if user confirmed
    if confirm == 'yes' or confirm == 'y':
        # Ask for quantity
        quantity = get_valid_integer_input("Enter quantity: ", 1)
        
        # Ask for customer name
        customer_name = input("Enter your name: ")
        
        purchase = Purchase(selected_ticket, quantity, customer_name)
        
        # Try to save the purchase
        if purchase_manager.save_purchase(purchase):
            # If successful, show the purchase summary
            print(purchase.get_summary())
            # Print success message
            print(" Purchase completed successfully!")
            # Print confirmation that it was saved
            print(" Purchase details saved to file.")
        else:
            # If saving failed, print error
            print(" Purchase completed but failed to save to file.")
    else:
        # User cancelled the purchase
        print("Purchase cancelled.")
    
    input("\nPress Enter to continue...")


# This function runs the main customer interface
def customer_interface(ticket_manager, purchase_manager):
    # Keep looping until user chooses to exit
    while True:
        # Clear screen
        clear_screen()
        # Print welcome header
        print("\n" + "="*60)
        # Print title
        print("NCT BUS TICKETS - CUSTOMER PORTAL".center(60))
        # Print separator
        print("="*60)
        
        # Define menu options for customer
        options = [
            "View All Categories",
            "Browse Tickets by Category",
            "Purchase Ticket",
            "Exit to Main Menu"
        ]
        
        # Display menu and get user choice
        choice = display_menu(options)
        
        # Check which option was chosen
        if choice == 1:
            # View all categories
            view_categories(ticket_manager)
            # Wait for user
            input("\nPress Enter to continue...")
        elif choice == 2:
            # Browse tickets in a category
            view_tickets_in_category(ticket_manager)
        elif choice == 3:
            # Purchase a ticket
            purchase_ticket(ticket_manager, purchase_manager)
        elif choice == 4:
            # Exit back to main menu
            print("\nReturning to main menu...")
            # Break out of the loop
            break



# This function allows admin to update ticket prices
def update_prices(ticket_manager):
    # Clear screen
    clear_screen()
    # Print header
    print("\n" + "="*60)
    # Print title
    print("UPDATE TICKET PRICES".center(60))
    # Print separator
    print("="*60)
    
    # Get all categories
    categories = ticket_manager.get_all_categories()
    
    # Show each category
    for i, category in enumerate(categories, 1):
        # Print category with number
        print(f"{i}. {category}")
    
    # Print separator
    print("-"*60)
    
    # Get category choice
    category_choice = get_valid_integer_input("Select category: ", 1, len(categories))
    
    # Get selected category name
    selected_category = categories[category_choice - 1]
    
    tickets = ticket_manager.get_tickets_by_category(selected_category)
    
    # Clear screen
    clear_screen()
    # Print header
    print("\n" + "="*60)
    # Print title with category
    print(f"UPDATE PRICES - {selected_category}".center(60))
    # Print separator
    print("="*60)
    
    # Show each ticket
    for i, ticket in enumerate(tickets, 1):
        print(f"{i}. {ticket.topup_title} - Current: {ticket.get_price_in_pounds()}")
    
    # Print separator
    print("-"*60)
    
    ticket_choice = get_valid_integer_input("Select ticket to update: ", 1, len(tickets))
    
    selected_ticket = tickets[ticket_choice - 1]
    
    # Show current price
    print(f"\nCurrent price: {selected_ticket.get_price_in_pounds()}")
    
    # Ask for new price in pounds
    new_price_pounds = float(input("Enter new price in pounds (e.g., 5.50): "))
    
    # Convert pounds to pence
    new_price_pence = int(new_price_pounds * 100)
    
    # Update the ticket price
    if ticket_manager.update_ticket_price(selected_ticket.topup_id, new_price_pence):
        # If successful, print message
        print(f" Price updated successfully to £{new_price_pounds:.2f}")
        
        # Ask if admin wants to save changes to file
        save_confirm = input("\nSave changes to file? (yes/no): ").lower()
        
        # If confirmed
        if save_confirm == 'yes' or save_confirm == 'y':
            # Save to file
            ticket_manager.save_tickets_to_csv()
    else:
        # If update failed, print error
        print(" Failed to update price.")
    
    # Wait for user
    input("\nPress Enter to continue...")


# This function shows statistics about all tickets
def view_statistics(ticket_manager):
    # Clear screen
    clear_screen()
    # Print header
    print("\n" + "="*60)
    # Print title
    print("TICKET STATISTICS".center(60))
    # Print separator
    print("="*60)
    
    total_tickets = len(ticket_manager.tickets)
    # Print total tickets
    print(f"\nTotal number of ticket types: {total_tickets}")
    
    # Get all categories
    categories = ticket_manager.get_all_categories()
    # Print number of categories
    print(f"Number of categories: {len(categories)}")
    
    # Print category breakdown header
    print("\nTickets per category:")
    # Print separator
    print("-"*60)
    
    # Loop through each category
    for category in categories:
        # Get tickets in this category
        tickets_in_category = ticket_manager.get_tickets_by_category(category)
        # Print category name and count
        print(f"{category}: {len(tickets_in_category)} ticket types")
    
    # Print separator
    print("="*60)
    
    # Wait for user
    input("\nPress Enter to continue...")


# This function runs the main administrator interface
def administrator_interface(ticket_manager):
    # Keep looping until admin chooses to exit
    while True:
        # Clear screen
        clear_screen()
        # Print header
        print("\n" + "="*60)
        # Print title
        print("NCT BUS TICKETS - ADMINISTRATOR PORTAL".center(60))
        # Print separator
        print("="*60)
        
        # Define admin menu options
        options = [
            "View All Tickets",
            "Update Ticket Prices",
            "View Statistics",
            "Exit to Main Menu"
        ]
        
        # Display menu and get choice
        choice = display_menu(options)
        
        # Check which option was chosen
        if choice == 1:
            # View all tickets
            view_tickets_in_category(ticket_manager)
        elif choice == 2:
            # Update prices
            update_prices(ticket_manager)
        elif choice == 3:
            # View statistics
            view_statistics(ticket_manager)
        elif choice == 4:
            # Exit to main menu
            print("\nReturning to main menu...")
            # Break out of loop
            break



def main():
    # Clear screen at start
    clear_screen()
    
    # Print welcome banner
    print("\n" + "="*60)
    # Print program title
    print("NCT BUS TICKET MANAGEMENT SYSTEM".center(60))
    # Print separator
    print("="*60)
    # Print loading message
    print("\nInitializing system...")
    
    # Create a TicketManager object with our CSV filename
    # This is the filename provided by your instructor
    ticket_manager = TicketManager('mobile_products.csv')
    
    # Create a PurchaseManager object
    purchase_manager = PurchaseManager()
    
    # Check if tickets were loaded successfully
    if len(ticket_manager.tickets) == 0:
        print("\n No tickets loaded. Please check your CSV file.")
        # Wait for user
        input("\nPress Enter to exit...")
        # Exit the program
        return
    
    while True:
        # Clear screen
        clear_screen()
        # Print main menu header
        print("\n" + "="*60)
        # Print title
        print("NCT BUS TICKET SYSTEM - MAIN MENU".center(60))
        # Print separator
        print("="*60)
        
        # Define main menu options
        options = [
            "Customer Portal (Browse & Purchase Tickets)",
            "Administrator Portal (Manage System)",
            "Exit Program"
        ]
        
        # Display menu and get choice
        choice = display_menu(options)
        
        # Check which option was chosen
        if choice == 1:
            # Go to customer interface
            customer_interface(ticket_manager, purchase_manager)
        elif choice == 2:
            # Go to administrator interface
            administrator_interface(ticket_manager)
        elif choice == 3:
            # Exit program
            clear_screen()
            # Print goodbye message
            print("\n" + "="*60)
            # Print thank you message
            print("Thank you for using NCT Bus Ticket System!".center(60))
            # Print separator
            print("="*60 + "\n")
            # Break out of loop to end program
            break


if __name__ == "__main__":
    main()