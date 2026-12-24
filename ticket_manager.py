# CREATE
def create_ticket(tickets):
    ticket_id = len(tickets) + 1

    ticket = {
        "id": ticket_id,
        "name": input("Enter name: "),
        "issue": input("Enter issue: "),
        "priority": input("Enter priority: ").strip().title(),
        "status": "Open"
    }
        
    tickets.append(ticket)
    print(f"\nTicket #{ticket_id} created successfully!\n")

# READ
def view_tickets(tickets):
    if len(tickets) == 0:
        print("No tickets available.")
        return

    print("\n===== All Tickets =====")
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
    target_id = int(input("Enter Ticket ID: "))
    ticket = find_ticket(tickets, target_id)

    if ticket is None:
        print("Ticket not found.")
        return
    
    if ticket["status" == "Resolved"]:
        print("Ticket is lready resolved.")
        return
    
    ticket["status"] = "Resolved"
    print(f"Ticket #{target_id} resolved successfully!")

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
    print("5. Exit")

# MAIN
def main():
    tickets = []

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
            print("Thank you for using IT Help Desk!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()