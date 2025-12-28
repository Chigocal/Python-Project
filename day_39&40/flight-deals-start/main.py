#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from datetime import datetime, timedelta
from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager

data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
flight_search = FlightSearch()
notification_manager = NotificationManager()

ORIGIN_CITY_IATA = "LOS"

if sheet_data[0]["iataCode"] == "":
    for row in sheet_data:
        row["iataCode"] = flight_search.get_destination_code(row["city"])
    data_manager.destination_data = sheet_data
    data_manager.update_destination_codes()

destinations = {
    data["iataCode"]: {
        "id": data["id"],
        "city": data["city"],
        "price": data["lowestPrice"]
    } for data in sheet_data
}

customer_data = data_manager.get_customer_emails()
customer_email_list = [row["whatIsYourEmail?"] for row in customer_data]
# Note: The column name 'whatIsYourEmail?' depends on your Google Sheet header. 
# Sheety converts 'What is your email?' to camelCase like 'whatIsYourEmail?'.
# Check your sheet if this key is different (e.g. 'email').


tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))

for destination in sheet_data:
    flight = flight_search.check_flights(
        ORIGIN_CITY_IATA,
        destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today
    )

    if flight is None:
        flight = flight_search.check_flights(
            ORIGIN_CITY_IATA,
            destination["iataCode"],
            from_time=tomorrow,
            to_time=six_month_from_today,
            is_direct=False
        )
    
    if flight is None:
        continue

    if float(flight.price) < destination["lowestPrice"]:
        message_body = f"Low price alert! Only GBP{flight.price} to fly from {flight.origin_city}-{flight.origin_airport} to {flight.destination_city}-{flight.destination_airport}, from {flight.out_date} to {flight.return_date}."
        if flight.stops > 0:
            message_body += f"\nFlight has {flight.stops} stop(s)."

        notification_manager.send_whatsapp(
            message_body=message_body
        )
        
        notification_manager.send_emails(emails=customer_email_list, message=message_body)
        
        # Update the Google Sheet with the new lower price
        data_manager.update_destination_price(city_id=destination["id"], price=flight.price)


