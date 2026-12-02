import csv
from event import Event


class EventManager:
    """Manages event items"""

    def __init__(self, events=None):
        if events is None:
            self._events = []
        else:
            self._events = events

    #getters

    def get_events(self):
        return self._events

    def __str__(self):
        result = ""
        for event in self._events:
            result = result + str(event) + "\n"
        return result

    def __repr__(self):
        return repr(self._events)

    #modifications, add remove and edit 
    
    def add_event(self, event):
        if not isinstance(event, Event):
            raise ValueError("event must be a member of Event")
        for i in self._events:
            if i == event:
                raise ValueError("An event with the same details already exists")
        self._events.append(event)

    def remove_event(self, event):
        for i in self._events:
            if i == event:
                self._events.remove(i)
                return

    def edit_event(self, old_event, new_event):
        if not isinstance(new_event, Event):
            raise ValueError("new_event must be a member of Event")
        # check old_events existence
        found = False
        for i in self._events:
            if i == old_event:
                found = True
            if not found:
                raise ValueError("This event does not exist")
        #check new event is not a duplicate of any other events
        for i in self._events:
             if i == new_event and i != old_event:
                raise ValueError("An event such as this already exists")
        # replace events
        for i in range(len(self._events)):
            if self._events[i] == old_event:
                self._events[i] = new_event
                return

    #search function
    
    def search_by_name(self, name):
        results = []
        for event in self._events:
            if event.get_name() == name:
                results.append(event)
        return results

    def search_by_revenue(self, min_revenue, max_revenue):
        if min_revenue > max_revenue:
            raise ValueError("min cannot be greater than max")
        results = []
        for event in self._events:
            revenue = event.get_total_revenue()
            if revenue >= min_revenue and revenue <= max_revenue:
                results.append(event)
        return results

    def get_events_by_category_and_family_friendly(self, category, family_friendly):
        results = []
        for event in self._events:
            if event.get_category() == category and event.get_family_friendly() == family_friendly:
                results.append(event)
        return results
    
    #calculations
    
    def get_revenue_per_category(self):
        revenue_dict = {}
        for event in self._events:
            category = event.get_category()
            if category not in revenue_dict:
                revenue_dict[category] = 0.0
            revenue_dict[category] = revenue_dict[category] + event.get_total_revenue()
        # round totals to 2dp
        for category in revenue_dict:
            revenue_dict[category] = round(revenue_dict[category], 2)
        return revenue_dict

    def get_tickets_remaining_by_category(self):
        tickets_dict = {}
        for event in self._events:
            category = event.get_category()
            if category not in tickets_dict:
                tickets_dict[category] = 0
            tickets_dict[category] = tickets_dict[category] + event.get_tickets_remaining()
        return tickets_dict

    #file stuff
    
    def load_from_file(self, file_name):
        with open(file_name, newline="") as f:
            reader = csv.reader(f)
            next(reader)  # skip first
            for row in reader:
                try:
                    name      = row[0]
                    venue     = row[1]
                    date      = row[2]
                    capacity  = int(row[3])

                    # break down ticket prices
                    ticket_prices = {}
                    if row[4] != "":
                        for pair in row[4].split(";"):
                            tier, price = pair.split(":")
                            ticket_prices[tier] = float(price)

                    # break dowj tickets sold
                    tickets_sold = {}
                    if row[5] != "":
                        for pair in row[5].split(";"):
                            tier, sold = pair.split(":")
                            tickets_sold[tier] = int(sold)

                    category = row[6]
                    family_friendly = row[7].strip().upper() == "TRUE"

                    event = Event(name, venue, date, capacity,
                                  ticket_prices, tickets_sold,
                                  category, family_friendly)
                    
                    self.add_event(event)
                except Exception:
                    # skip any row whichis invalid
                    continue

    def save_to_file(self, file_name="sample_events.csv"):
        with open(file_name, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "venue", "date", "capacity",
                             "ticket_prices", "tickets_sold",
                             "category", "family_friendly"])
            for event in self._events:
                # make a string for tick prices
                prices_parts = []
                for tier, price in event.get_ticket_prices().items():
                    prices_parts.append(tier + ":" + str(price))
                prices_str = ";".join(prices_parts)

                # string fo ticks sold
                sold_parts = []
                for tier, sold in event.get_tickets_sold().items():
                    sold_parts.append(tier + ":" + str(sold))
                sold_str = ";".join(sold_parts)

                writer.writerow([
                    event.get_name(),
                    event.get_venue(),
                    event.get_date(),
                    event.get_capacity(),
                    prices_str,
                    sold_str,
                    event.get_category(),
                    event.get_family_friendly(),
                ])