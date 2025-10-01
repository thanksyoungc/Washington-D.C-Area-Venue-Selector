# Title: Washington D.C Area Venue Selector
# Name: Carter Wilson

# Venues and Their Capacity Sizes
venues = {
    "Union Stage": 350,
    "The Fillmore Silver Spring": 1300,
    "Echostage": 3000,
    "The Anthem": 5000
}

# Asking the user to input how many tickets their artist can realistically sell(Has to be a valid integer value)
while True:
    try:
        tickets = int(input("How many tickets can the artist sell (estimated)? "))
        break
    except ValueError:
        print("Invalid input! Please enter a whole integer.")

# If the tickets estimated to be sold are under 180 tickets and over 5000 tickets the venue size cannot be selected
if tickets < 180 or tickets > 5000:
    print("Venues Are Unavailable at this time! Please contact another venue to fulfill your needs!")
else:
    chosen_venue = None
    for a, b in sorted(venues.items(), key=lambda x: x[1]):          # This decides what venue to choose based on what the user inputed for "tickets"
        if tickets <= b:
            chosen_venue = (a, b)
            break

    # This shows the venue capacity and calculates the percentage of tickets sold based on the capacity of the venue!
    capacity = chosen_venue[1]
    percentage = round((tickets / capacity) * 100, 2)
    
    # Prints out the result of the data!
    print("The Estimated Venue and Ticket Sales Percentage are:")
    print(chosen_venue[0], ":", tickets, "/", capacity, "Tickets Sold Relative To The Venue's Capacity", "(",(percentage),"% )")