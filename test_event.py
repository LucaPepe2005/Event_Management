
import unittest
from event import Event


#tesing for both event AND event_manager in one file
#share helpers
def make_event(name="Open Mic Night", venue="The Cluny", date="2026-11-14",
               capacity=100, ticket_prices=None, tickets_sold=None,
               category="music", family_friendly=False):
    """return a valid event"""
    if ticket_prices is None:
        ticket_prices = {"standard": 5.0, "vip": 12.5}
    if tickets_sold is None:
        tickets_sold = {"standard": 75}
    return Event(name, venue, date, capacity, ticket_prices,
                 tickets_sold, category, family_friendly)


#task 1 test

class TestEventGetters(unittest.TestCase):
    """Tests getters return value of constructor"""

    def setUp(self):
        self.event = make_event()

    def test_get_name(self):
        self.assertEqual(self.event.get_name(), "Open Mic Night")

    def test_get_venue(self):
        self.assertEqual(self.event.get_venue(), "The Cluny")

    def test_get_date(self):
        self.assertEqual(self.event.get_date(), "2026-11-14")

    def test_get_capacity(self):
        self.assertEqual(self.event.get_capacity(), 100)

    def test_get_ticket_prices(self):
        self.assertEqual(self.event.get_ticket_prices(),
                         {"standard": 5.0, "vip": 12.5})

    def test_get_tickets_sold(self):
        self.assertEqual(self.event.get_tickets_sold(), {"standard": 75})

    def test_get_category(self):
        self.assertEqual(self.event.get_category(), "music")

    def test_get_family_friendly(self):
        self.assertFalse(self.event.get_family_friendly())


#test calcs
class TestEventCalculations(unittest.TestCase):
    """
    tests different cases for tickets sold, remaining and total revenue getters"""

    def test_total_tickets_sold_normal(self):
        """normal: two tiers with sales"""
        event = make_event(tickets_sold={"standard": 75, "vip": 10})
        self.assertEqual(event.get_total_tickets_sold(), 85)

    def test_total_tickets_sold_empty(self):
        """boundary: nothing sold yet"""
        event = make_event(tickets_sold={})
        self.assertEqual(event.get_total_tickets_sold(), 0)

    def test_total_tickets_sold_exactly_sold_out(self):
        """test for full house"""
        event = make_event(capacity=220,
                           ticket_prices={"standard": 25.0, "vip": 60.0},
                           tickets_sold={"standard": 180, "vip": 40})
        self.assertEqual(event.get_total_tickets_sold(), 220)

    def test_tickets_remaining_normal(self):
        event = make_event(capacity=100, tickets_sold={"standard": 75})
        self.assertEqual(event.get_tickets_remaining(), 25)

    def test_tickets_remaining_zero(self):
        """boundary of sold out"""
        event = make_event(capacity=220,
                           ticket_prices={"standard": 25.0, "vip": 60.0},
                           tickets_sold={"standard": 180, "vip": 40})
        self.assertEqual(event.get_tickets_remaining(), 0)

    def test_tickets_remaining_all_available(self):
        """boundary for all tickets remaining """
        event = make_event(capacity=100, tickets_sold={})
        self.assertEqual(event.get_tickets_remaining(), 100)

    def test_total_revenue_normal(self):
        """75 standard at 5.0 + 0 vip = 375.0"""
        event = make_event(tickets_sold={"standard": 75})
        self.assertEqual(event.get_total_revenue(), 375.0)

    def test_total_revenue_two_tiers(self):
        """75 * 5.0 + 10 * 12.5 = 375 + 125 = 500.0"""
        event = make_event(tickets_sold={"standard": 75, "vip": 10})
        self.assertEqual(event.get_total_revenue(), 500.0)

    def test_total_revenue_nothing_sold(self):
        """boundary for no tickets sold therefore no revenue"""
        event = make_event(tickets_sold={})
        self.assertEqual(event.get_total_revenue(), 0.0)


class TestEventEquality(unittest.TestCase):
    """Test __eq__ and __hash__"""

    def test_equal_same_name_venue_date(self):
        e1 = make_event()
        e2 = make_event(capacity=999, ticket_prices={"standard": 99.0},
                        category="comedy")
        self.assertEqual(e1, e2)

    def test_not_equal_different_date(self):
        e1 = make_event(date="2026-11-14")
        e2 = make_event(date="2026-12-01")
        self.assertFalse(e1 == e2)

    def test_not_equal_different_venue(self):
        e1 = make_event(venue="The Cluny")
        e2 = make_event(venue="City Hall, Newcastle")
        self.assertFalse(e1 == e2)

    def test_hash_equal_events_match(self):
        e1 = make_event()
        e2 = make_event(capacity=999, ticket_prices={"standard": 99.0})
        self.assertEqual(hash(e1), hash(e2))


class TestEventValidation(unittest.TestCase):
    """Test that the constructor raises an error for bad inputs, like blanks and negative values"""

    def test_blank_name_raises(self):
        with self.assertRaises(ValueError):
            make_event(name=" ")

    def test_blank_venue_raises(self):
        with self.assertRaises(ValueError):
            make_event(venue="")

    def test_blank_date_raises(self):
        with self.assertRaises(ValueError):
            make_event(date="")

    def test_blank_category_raises(self):
        with self.assertRaises(ValueError):
            make_event(category="")

    def test_zero_capacity_raises(self):
        with self.assertRaises(ValueError):
            make_event(capacity=0)

    def test_negative_capacity_raises(self):
        with self.assertRaises(ValueError):
            make_event(capacity=-1)

    def test_bool_capacity_raises(self):
        """bool is a subclass of int so must be excluded"""
        with self.assertRaises(ValueError):
            make_event(capacity=True)

    def test_non_bool_family_friendly_raises(self):
        with self.assertRaises(ValueError):
            make_event(family_friendly="yes")

    def test_empty_ticket_prices_raises(self):
        with self.assertRaises(ValueError):
            make_event(ticket_prices={})

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            make_event(ticket_prices={"standard": -1.0})

    def test_integer_price_raises(self):
        """prices must be float"""
        with self.assertRaises(ValueError):
            make_event(ticket_prices={"standard": 5})

    def test_unknown_tier_in_tickets_sold_raises(self):
        with self.assertRaises(ValueError):
            make_event(tickets_sold={"backstage": 10})

    def test_negative_tickets_sold_raises(self):
        with self.assertRaises(ValueError):
            make_event(tickets_sold={"standard": -1})

    def test_over_capacity_raises(self):
        """boundary of one ticket over capacity"""
        with self.assertRaises(ValueError):
            make_event(capacity=100,
                       ticket_prices={"standard": 5.0},
                       tickets_sold={"standard": 101})

if __name__ == "__main__":
    unittest.main(verbosity=2)












