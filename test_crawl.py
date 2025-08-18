import unittest
from crawl import normalize_url

class TestCrawl(unittest.TestCase):

    def test_normalize_url_https(self):
        self.assertEqual(normalize_url('blog.boot.dev/path'), 'https://blog.boot.dev/path')

    def test_normalize_url_endslash(self):
        self.assertEqual(normalize_url('http://blog.boot.dev/path'), 'https://blog.boot.dev/path/')

    def test_normalize_url_port(self):
        self.assertEqual(normalize_url('http://docs.python.org:80/3/library/urllib.parse.html?'), 'https://docs.python.org/3/library/urllib.parse.html')

                                       
if __name__ == "MAIN":
    unittest.main()