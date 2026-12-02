
class Event:
    """
    represents a ticketed event at a venue on a given date, events can be identified
    using name, venue and date
    """

    def __init__(self, name, venue, date, capacity, ticket_prices,
                 tickets_sold, category, family_friendly):
        """
        initialises and validates each argument at the beginning, will raise an
        errpr if an argument does not make sense
        """

        # check strings arent empty
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("name must be a non-empty string")
        if not isinstance(venue, str) or venue.strip() == "":
            raise ValueError("venue must be a non-empty string")
        if not isinstance(date, str) or date.strip() == "":
            raise ValueError("date must be a non-empty string in the format YYYY-MM-DD")
        if not isinstance(category, str) or category.strip() == "":
            raise ValueError("category must be a non-empty string")

        # capacity must be a psitive integer
        
        # type() is used as bool is a subclass of int
        if type(capacity) is not int or capacity <= 0:
            raise ValueError("capacity should be a positive integer")

        # check ff is bool
        if not isinstance(family_friendly, bool):
            raise ValueError("family_friendly must be True or False")

        # check ticket_prices is a dictionary holding at least one tier
        if not isinstance(ticket_prices, dict) or len(ticket_prices) == 0:
            raise ValueError("ticket_prices must be a dictionary with one tier at least")
        for tier in ticket_prices:
            if not isinstance(tier, str) or tier.strip() == "":
                raise ValueError("tier names must be non-empty strings too")
            if not isinstance(ticket_prices[tier], float):
                raise ValueError("price for tier '" + tier + "' has to be a float")
            if ticket_prices[tier] < 0:
                raise ValueError("price for tier '" + tier + "' cannot be negative")

        # check valid tiers and >= 0
        # and total cannot be hiugher than capacity
        if not isinstance(tickets_sold, dict):
            raise ValueError("tickets_sold must be a dict")
        total_sold = 0
        for tier in tickets_sold:
            if tier not in ticket_prices:
                raise ValueError("tickets_sold tier '" + tier + "' is not valid from ticket_prices")
            quantity = tickets_sold[tier]
            if type(quantity) is not int or quantity < 0:
                raise ValueError("quantity for tier '" + tier + "' must be a positive int")
            total_sold += quantity
        if total_sold > capacity:
            raise ValueError("tickets sold (" + str(total_sold) + ") cannot exceed capacity ("
                             + str(capacity) + ")")

        # store the values
        self._name = name
        self._venue = venue
        self._date = date
        self._capacity = capacity
        self._ticket_prices = dict(ticket_prices)
        self._tickets_sold = dict(tickets_sold)
        self._category = category
        self._family_friendly = family_friendly

    # GETTERS
    """returns getters for different parametrs"""
    def get_name(self):
        return self._name
    def get_venue(self):      
        return self._venue
    def get_date(self):      
        return self._date
    def get_capacity(self):      
        return self._capacity
    def get_ticket_prices(self):
        return dict(self._ticket_prices)
    def get_tickets_sold(self):
        return dict(self._tickets_sold)
    def get_category(self):
        return self._category
    def get_family_friendly(self):
        return self._family_friendly



    # string reps
    def __str__(self):
        """Return a human understood string representation"""
        return (f"{self._name},{self._venue},{self._date},{self._capacity},"
                f"{self._ticket_prices},{self._tickets_sold},"
                f"{self._category},{self._family_friendly}")

    def __repr__(self):
        """Return an unambiguous string which can be used for reproducability"""
        return (f"Event({self._name!r},{self._venue!r},{self._date!r},"
                f"{self._capacity!r},{self._ticket_prices!r},"
                f"{self._tickets_sold!r},{self._category!r},"
                f"{self._family_friendly!r})")

    # equality and hashing
    def __eq__(self, other):
        """Two events are equal if name, venue and date are the same"""
        if not isinstance(other, Event):
            return False
        return (self._name == other.get_name()
                and self._venue == other.get_venue()
                and self._date == other.get_date())

    def __hash__(self):
        """Return a hash matching __eq__"""
        return hash((self._name, self._venue, self._date))
    
    
    # calculations
    def get_total_tickets_sold(self):
        """Return the total number of tickets sold across all tiers.

        a tier not in tickets_sold will count as 0
        """
        total = 0
        for tier in self._tickets_sold:
            total += self._tickets_sold[tier]
        return total

    def get_tickets_remaining(self):
        """Return the number of tickets left"""
        return self._capacity - self.get_total_tickets_sold()

    def get_total_revenue(self):
        """Return the total revenue through every tier, to 2dp"""
        total = 0.0
        for tier in self._tickets_sold:
            total += self._tickets_sold[tier] * self._ticket_prices[tier]
        return round(total, 2)
    
    
    
    
    
    
    
    
    
    
    
    
    
