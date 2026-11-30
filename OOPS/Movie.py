class Movie:
    def __init__(self, movie_name, total_seat, ticket_price):
        self.movie_name = movie_name
        self.total_seat = total_seat
        self.ticket_price = ticket_price
        self.booked_seat = 0
    
    def show_staus(self):
        seats_available = self.total_seat - self.booked_seat
        
        print(f"Movie Name: {self.movie_name}")
        print(f"Seats Available: {seats_available}")
        print(f"Total Booked Seats: {self.booked_seat}")
    
    def book_ticket(self, num_ticket):
        seats_available = self.total_seat - self.booked_seat
        if (seats_available - num_ticket) >= 0:
            confirmation = input(f"Confirm Booking of {num_ticket} ticket? amount is Rs{num_ticket * self.ticket_price}, Yes or No?: ")
            if confirmation.lower() == "yes":
                self.booked_seat += num_ticket
                print (f"You have booked {num_ticket} ticket for {self.movie_name}.")
            elif confirmation.lower() == "no":
                print (f"You have cancelled the booking of {self.movie_name}")
            
            else:
                print ( "Invalid Input. Restart")
        else :
            print ("Sorry, not enough seats Available.")

raone = Movie("Ra-one", 30, 350)
raone.show_staus()
raone.book_ticket(130)