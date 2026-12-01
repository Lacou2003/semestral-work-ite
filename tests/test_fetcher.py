"""Tests for the CNB rates fetcher. The network is replaced by a mock."""

import unittest
# patch lets us temporarily replace a function with a fake one (a "mock")
from unittest.mock import patch

# we need requests only to create fake network errors
import requests

from src.fetcher import fetch_rates_text


class TestFetchRatesText(unittest.TestCase):
    """Tests for fetch_rates_text, without real internet access."""

    # replace requests.get INSIDE src/fetcher.py by a fake during this test
    # the fake is given to the test as the parameter "mock_get"
    @patch("src.fetcher.requests.get")
    def test_returns_text(self, mock_get):
        """The text of the CNB response is returned unchanged."""
        # tell the fake: when called, return a response whose .text is this string
        mock_get.return_value.text = "25 Nov 2026 #226"
        # call our real fetcher (it uses the fake requests.get without knowing it)
        result = fetch_rates_text()
        # check that the fetcher returned the text from the fake response
        self.assertEqual(result, "25 Nov 2026 #226")

    @patch("src.fetcher.requests.get")
    def test_no_connection(self, mock_get):
        """A network failure is turned into a ConnectionError."""
        # tell the fake: when called, raise a connection error (like no Wi-Fi)
        mock_get.side_effect = requests.ConnectionError
        # check that our fetcher turns it into our own ConnectionError
        with self.assertRaises(ConnectionError):
            fetch_rates_text()

    @patch("src.fetcher.requests.get")
    def test_server_error(self, mock_get):
        """An HTTP error from the server is turned into a ConnectionError."""
        # the download "works", but raise_for_status() raises an HTTP error
        # (like when the server answers 404 Not Found or 500 Server Error)
        mock_get.return_value.raise_for_status.side_effect = requests.HTTPError
        # check that our fetcher also turns it into a ConnectionError
        with self.assertRaises(ConnectionError):
            fetch_rates_text()