import requests
from flight_data import FlightData

import os
from dotenv import load_dotenv

load_dotenv()

TEQUILA_ENDPOINT = "https://tequila-api.kiwi.com"
TEQUILA_API_KEY = "YOUR KEY HERE"
# Note: The instructions mention Amadeus, but common solutions for this "Day 39" project often also refer to Tequila/Kiwi.
# However, the provided HTML explicitly links to Amadeus docs. So I will use Amadeus API as requested.

AMADEUS_ENDPOINT = "https://test.api.amadeus.com/v1"
AMADEUS_API_KEY = os.environ.get("AMADEUS_API_KEY")
AMADEUS_SECRET = os.environ.get("AMADEUS_SECRET")

class FlightSearch:

    def __init__(self):
        self._token = self._get_new_token()

    def _get_new_token(self):
        header = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        body = {
            'grant_type': 'client_credentials',
            'client_id': AMADEUS_API_KEY,
            'client_secret': AMADEUS_SECRET
        }
        response = requests.post(url="https://test.api.amadeus.com/v1/security/oauth2/token", headers=header, data=body)
        print(f"Token response: {response.text}") # Debugging
        return response.json()['access_token']

    def get_destination_code(self, city_name):
        headers = {"Authorization": f"Bearer {self._token}"}
        query = {
            "keyword": city_name,
            "max": 1,
            "include": "AIRPORTS",
        }
        response = requests.get(
            url="https://test.api.amadeus.com/v1/reference-data/locations/cities",
            headers=headers,
            params=query
        )
        try:
            code = response.json()["data"][0]["iataCode"]
        except (IndexError, KeyError):
            print(f"No code found for {city_name}.")
            return "Not Found"
        return code

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time, is_direct=True):
        headers = {"Authorization": f"Bearer {self._token}"}
        query = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": 1,
            "currencyCode": "GBP",
            "nonStop": "true" if is_direct else "false",
            "max": 10
        }
        
        # Note: Amadeus Flight Offers Search v2
        response = requests.get(
            url="https://test.api.amadeus.com/v2/shopping/flight-offers",
            headers=headers,
            params=query
        )
        
        try:
            data = response.json()["data"][0]
        except (IndexError, KeyError):
            print(f"No flights found for {destination_city_code}.")
            return None

        # distinct handling for direct vs indirect could be done here, 
        # but Amadeus structure is consistent.
        # We just need to check segment count for stops.
        
        out_itinerary = data["itineraries"][0]
        return_itinerary = data["itineraries"][1]
        
        # Calculate stops (assuming stops on the way out)
        stops = len(out_itinerary["segments"]) - 1
        
        flight_data = FlightData(
            price=data["price"]["total"],
            origin_city=origin_city_code,
            origin_airport=out_itinerary["segments"][0]["departure"]["iataCode"],
            destination_city=destination_city_code,
            destination_airport=out_itinerary["segments"][-1]["arrival"]["iataCode"], # Last segment arrival
            out_date=out_itinerary["segments"][0]["departure"]["at"].split("T")[0],
            return_date=return_itinerary["segments"][0]["departure"]["at"].split("T")[0],
            stops=stops
        )
        return flight_data