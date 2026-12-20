import unittest
from events import event_record

class TestEvents(unittest.TestCase):
    def test_extra_fields_removed(self):
        item = {"event": "open", "outcome": "ok", "email": "sample@example.invalid"}
        self.assertEqual(event_record(item), {"event": "open", "outcome": "ok"})

    def test_unexpected_values(self):
        self.assertEqual(event_record({"event": [], "outcome": "private note"}),
                         {"event": "other", "outcome": "unknown"})

    def test_missing_fields(self):
        self.assertEqual(event_record({}), {"event": "other", "outcome": "unknown"})
