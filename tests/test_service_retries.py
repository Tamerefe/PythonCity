import unittest
from unittest.mock import Mock, call, patch

import requests

from Builds.Consulate import maps


class ServiceRetryTests(unittest.TestCase):
    def test_trends_recovers_after_timeout(self):
        feed = Mock(content=b"<rss><channel><item><title>Ankara</title></item></channel></rss>")
        with patch.object(maps.requests, "get", side_effect=[requests.Timeout(), feed]) as get:
            self.assertEqual(maps.region_search("TR"), "Ankara")
        url = "https://trends.google.com/trending/rss"
        self.assertEqual(get.call_args_list, [
            call(url, params={"geo": "TR"}, timeout=10),
            call(url, params={"geo": "TR"}, timeout=(10, 20)),
        ])

    def test_weather_retries_each_stage_independently(self):
        location = Mock()
        location.json.return_value = {"results": [{"latitude": 39.9, "longitude": 32.8}]}
        forecast = Mock()
        forecast.json.return_value = {"current": {"temperature_2m": 12}}
        replies = [requests.ConnectTimeout(), location, requests.ReadTimeout(), forecast]
        with patch.object(maps.requests, "get", side_effect=replies) as get:
            self.assertIn("12°C", maps.get_weather("Ankara"))
        lookup_url = "https://geocoding-api.open-meteo.com/v1/search"
        forecast_url = "https://api.open-meteo.com/v1/forecast"
        city = {"name": "Ankara", "count": 1}
        coordinates = {"latitude": 39.9, "longitude": 32.8, "current": "temperature_2m"}
        self.assertEqual(get.call_args_list, [
            call(lookup_url, params=city, timeout=10),
            call(lookup_url, params=city, timeout=(10, 20)),
            call(forecast_url, params=coordinates, timeout=10),
            call(forecast_url, params=coordinates, timeout=(10, 20)),
        ])

    def test_repeated_timeout_stops_after_second_attempt(self):
        for lookup, query, message in [
            (maps.region_search, "TR", "Trend information unavailable."),
            (maps.get_weather, "Ankara", "Weather information unavailable."),
        ]:
            with self.subTest(service=lookup.__name__):
                with patch.object(maps.requests, "get", side_effect=requests.Timeout) as get:
                    self.assertEqual(lookup(query), message)
                self.assertEqual(get.call_count, 2)
