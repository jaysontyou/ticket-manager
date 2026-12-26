def get_integer(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a valid integer.")

def get_nonempty_string(prompt):
    while True:
        value = input(prompt).strip()
        
        if value:
            return value

        print("Input cannot be empty.")
    
def get_priority():
    while True:
        priority = input("Enter priority: ").strip().title()

        if priority in ["High", "Medium", "Low"]:
            return priority
            
        print("Invalid priority. Try again.")

def get_positive_float(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number > 0:
                return number
            
            print("Number must be greater than zero.")
        
        except ValueError:
            print("Enter a valid number.")
        
            
if __name__ == "__main__":
    # Test functions
    ticket_id = get_integer("Enter ticket ID: ")
    name = get_nonempty_string("Enter name: ")
    priority = get_priority()
    hours = get_positive_float("Enter hours: ")

    print("\n===== Results =====")
    print(f"Ticket ID: {ticket_id}")
    print(f"Name: {name}")
    print(f"Priority: {priority}")
    print(f"Hours: {hours}")