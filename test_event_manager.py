import unittest
from event import Event
from event_manager import EventManager
#eventmanager test
#tesing for both event AND event_manager in one file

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

class TestEventManagerBasics(unittest.TestCase):
    """Test constructor and get_events"""

    def test_empty_by_default(self):
        manager = EventManager()
        self.assertEqual(manager.get_events(), [])

    def test_initialised_with_list(self):
        e = make_event()
        manager = EventManager([e])
        self.assertEqual(len(manager.get_events()), 1)


class TestEventManagerAddRemove(unittest.TestCase):
    """Testing adding and removing functions of EventManager""" 
    def setUp(self):
        self.manager = EventManager()
        self.event = make_event()

    def test_add_event(self):
        self.manager.add_event(self.event)
        self.assertEqual(len(self.manager.get_events()), 1)

    def test_add_duplicate_raises(self):
        self.manager.add_event(self.event)
        
        with self.assertRaises(ValueError):
            self.manager.add_event(make_event())  # same parameters

    def test_add_non_event_raises(self):
        with self.assertRaises(ValueError):
            self.manager.add_event("not an event")

    def test_remove_event(self):
        self.manager.add_event(self.event)
        self.manager.remove_event(self.event)
        self.assertEqual(self.manager.get_events(), [])

    def test_remove_event_not_in_list(self):
        """removing something not in list does nothing"""
        self.manager.remove_event(self.event)
        self.assertEqual(self.manager.get_events(), [])


class TestEventManagerEdit(unittest.TestCase):
    """testing the edit function of eventmanager under different boundaries"""
    def setUp(self):
        self.manager = EventManager()
        self.event = make_event()
        
        self.manager.add_event(self.event)

    def test_edit_event(self):
        new_event = make_event(capacity=200)
        
        self.manager.edit_event(self.event, new_event)
        self.assertEqual(self.manager.get_events()[0].get_capacity(), 200)

    def test_edit_event_not_found_raises(self):
        other = make_event(name="Jazz Night")
        
        with self.assertRaises(ValueError):
            self.manager.edit_event(other, make_event(capacity=200))

    def test_edit_event_new_duplicates_another_raises(self):
        second = make_event(name="Jazz Night")
        self.manager.add_event(second)
        
        # try to rename self.event to match second
        with self.assertRaises(ValueError):
            self.manager.edit_event(self.event, make_event(name="Jazz Night"))


class TestEventManagerSearch(unittest.TestCase):

    def setUp(self):
        self.manager = EventManager()
        self.e1 = make_event(name="Open Mic Night", category="music",
                             family_friendly=False,
                             ticket_prices={"standard": 5.0},
                             tickets_sold={"standard": 75})
        
        self.e2 = make_event(name="Jazz Night", venue="The Sage",
                             category="music", family_friendly=True,
                             ticket_prices={"standard": 10.0},
                             tickets_sold={"standard": 50})
        self.e3 = make_event(name="Kids Workshop", venue="Discovery Museum",
                             category="education", family_friendly=True,
                             ticket_prices={"standard": 3.0},
                             tickets_sold={"standard": 20})
        self.manager.add_event(self.e1)
        self.manager.add_event(self.e2)
        self.manager.add_event(self.e3)

    def test_search_by_name_found(self):
        results = self.manager.search_by_name("Jazz Night")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].get_name(), "Jazz Night")

    def test_search_by_name_not_found(self):
        results = self.manager.search_by_name("Nonexistent")
        self.assertEqual(results, [])

    def test_search_by_revenue_normal(self):

        results = self.manager.search_by_revenue(100.0, 400.0)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].get_name(), "Open Mic Night")


    def test_search_by_revenue_inverted_range_raises(self):
        with self.assertRaises(ValueError):
            self.manager.search_by_revenue(500.0, 100.0)

    def test_get_events_by_category_and_family_friendly(self):
        results = self.manager.get_events_by_category_and_family_friendly(
            "music", True)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].get_name(), "Jazz Night")

    def test_get_events_by_category_no_match(self):
        results = self.manager.get_events_by_category_and_family_friendly(
            "sport", True)
        self.assertEqual(results, [])


class TestEventManagerReports(unittest.TestCase):

    def setUp(self):
        self.manager = EventManager()
       
        self.manager.add_event(make_event(
            name="Open Mic Night", category="music",
            ticket_prices={"standard": 5.0}, tickets_sold={"standard": 75}))
        self.manager.add_event(make_event(
            name="Jazz Night", venue="The Sage", category="music",
            ticket_prices={"standard": 10.0}, tickets_sold={"standard": 50}))
        
        self.manager.add_event(make_event(
            name="Kids Workshop", venue="Discovery Museum",
            category="education",
            ticket_prices={"standard": 3.0}, tickets_sold={"standard": 20}))

    def test_revenue_per_category(self):
        result = self.manager.get_revenue_per_category()
        self.assertEqual(result["music"], 875.0)
        self.assertEqual(result["education"], 60.0)

    def test_tickets_remaining_by_category(self):
       
        result = self.manager.get_tickets_remaining_by_category()
        self.assertEqual(result["music"], 75)
        self.assertEqual(result["education"], 80)


class TestEventManagerFile(unittest.TestCase):
    """Test saving and laoding file round-trip"""

    def setUp(self):
        self.manager = EventManager()
        self.manager.add_event(make_event(
            name="Winter Gala", venue="City Hall, Newcastle",
            date="2026-12-05", capacity=500,
            ticket_prices={"standard": 25.0, "vip": 60.0},
            tickets_sold={"standard": 180, "vip": 40},
            category="music", family_friendly=True))
        
        self.manager.add_event(make_event(
            name="Robotics Workshop", venue="Urban Sciences Building",
            date="2026-10-03", capacity=60,
            ticket_prices={"standard": 15.0},
            tickets_sold={},
            category="education", family_friendly=True))

    def test_save_and_load(self):
        self.manager.save_to_file("test_output.csv")
        new_manager = EventManager()
        
        new_manager.load_from_file("test_output.csv")
        self.assertEqual(len(new_manager.get_events()), 2)

    def test_loaded_event_details_match(self):
        self.manager.save_to_file("test_output.csv")
        new_manager = EventManager()
        new_manager.load_from_file("test_output.csv")
        loaded = new_manager.search_by_name("Winter Gala")[0]
        
        self.assertEqual(loaded.get_venue(), "City Hall, Newcastle")
        self.assertEqual(loaded.get_capacity(), 500)
        self.assertEqual(loaded.get_total_tickets_sold(), 220)

    def test_load_skips_bad_rows(self):
        """a file with one invalid row should load the rest without crashing"""
        with open("test_bad.csv", "w", newline="") as f:
            f.write("name,venue,date,capacity,ticket_prices,tickets_sold,category,family_friendly\n")
            f.write("Good Show,The Cluny,2026-11-14,100,standard:5.0,standard:50,music,False\n")
            f.write(",,,,,,\n")  # bad row
            
        manager = EventManager()
        manager.load_from_file("test_bad.csv")
        self.assertEqual(len(manager.get_events()), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
