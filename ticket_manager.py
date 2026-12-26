import json
from validators import get_integer, get_nonempty_string, get_priority

# SEARCH
def search_tickets(tickets):
    keyword = get_nonempty_string("Enter search keyword: ").lower()
    matches = []

    for ticket in tickets:
        if keyword in ticket["name"].lower() or keyword in ticket["issue"].lower():
            matches.append(ticket)

    if not matches:
        print("No matching tickets found.")
        return

    view_tickets(matches)

# LOAD
def load_tickets():
    try: 
        with open("tickets.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
    except json.JSONDecodeError:
        print("Error: Ticket data is corrupted.")
        return None
# SAVE
def save_tickets(tickets):
    try:
        with open("tickets.json", "w") as file:
            json.dump(tickets, file, indent=4)
        return True
    
    except OSError as error:
        print(f"Error saving tickets: {error}")
        return False

def get_next_id(tickets):
    ticket_ids = []

    for ticket in tickets:
        ticket_ids.append(ticket["id"])

    if not tickets:
        return 1

    return max(ticket_ids) + 1


# CREATE
def create_ticket(tickets):
    ticket_id = get_next_id(tickets)

    ticket = {
        "id": ticket_id,
        "name": get_nonempty_string("Enter name: "),
        "issue": get_nonempty_string("Enter issue: "),
        "priority": get_priority(),
        "status": "Open"
    }
        
    tickets.append(ticket)
    if save_tickets(tickets):
        print(f"\nTicket #{ticket_id} created successfully!\n")
    else:
        tickets.pop()
        print("Ticket creation failed.")

# READ
def view_tickets(tickets, title="All Tickets"):
    if not tickets:
        print("No tickets available.")
        return

    print(f"\n===== {title} =====")
    for ticket in tickets:
        print(f"{ticket['id']} | {ticket['name']} | {ticket['issue']} | {ticket['priority']} | {ticket['status']}")

# FIND
def find_ticket(tickets, target_id):
    for ticket in tickets:
        if ticket["id"] == target_id:
            return ticket
    return None

# UPDATE
def resolve_ticket(tickets):
    target_id = get_integer("Enter Ticket ID: ")
    ticket = find_ticket(tickets, target_id)

    if ticket is None:
        print("Ticket not found.")
        return
    
    if ticket["status"] == "Resolved":
        print("Ticket is already resolved.")
        return
    
    ticket["status"] = "Resolved"

    if save_tickets(tickets):
        print(f"Ticket #{target_id} resolved successfully!")
    else:   
        ticket["status"] = "Open"
        print("Unable to resolve ticket.")

# COUNT
def count_tickets(tickets, key, value):
    count = 0

    for ticket in tickets:
        if ticket[key] == value:
            count += 1

    return count

# STATISTICS
def view_stats(tickets):
    total = len(tickets)
    open_count = count_tickets(tickets, "status", "Open")
    resolved = count_tickets(tickets, "status", "Resolved")
    high = count_tickets(tickets, "priority", "High")

    print("\n===== Ticket Statistics =====")
    print(f"Total tickets: {total}")
    print(f"Open tickets: {open_count}")
    print(f"Resolved tickets: {resolved}")
    print(f"High priority tickets: {high}")
   
# MENU
def display_menu():
    print("\n===== IT Help Desk =====")
    print("1. Create Ticket")
    print("2. View all tickets")
    print("3. Resolve ticket")
    print("4. View statistics")
    print("5. Search tickets")
    print("6. Exit")

# MAIN
def main():
    tickets = load_tickets()

    if tickets is None:
        print("Unable to start application.")
        return
    
    while True:
        display_menu()
        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            create_ticket(tickets)
        elif choice == "2":
            view_tickets(tickets)
        elif choice == "3":
            resolve_ticket(tickets)
        elif choice == "4":
            view_stats(tickets)
        elif choice == "5":
            search_tickets(tickets)
        elif choice == "6":
            print("Thank you for using IT Help Desk!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()