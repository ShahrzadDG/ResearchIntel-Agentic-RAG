import unittest
from types import SimpleNamespace
from researchintel.citations import check_citations

class CitationTests(unittest.TestCase):
    def test_known_and_unknown(self):
        evidence = {"a:p1:c0": SimpleNamespace(metadata={"url": "https://example.org"})}
        self.assertEqual(check_citations("[a:p1:c0] [b:p2:c1]", evidence), {"a:p1:c0": "https://example.org", "b:p2:c1": None})
    def test_no_citations(self):
        self.assertEqual(check_citations("No evidence", {}), {})
