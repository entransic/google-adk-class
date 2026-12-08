from google.adk.agents import LlmAgent

# tool 1: search flights
def search_flights(destination: str, departure_date: str) -> dict:
    """ searches for available flights to destination on a specific date 
        Use this tool when a customer wants to know flight options.

        args:
            destination (str): the destination city (e.g. Paris, Tokyo)
            departure_date  (str): departure date in YYY-MM-DD format

        returns:
            dict: flight search results
            on success: {'status':'success', 'flights':[...], 'count': N}
            on error: {'status':'failure', 'error_message':'explanation'}

    """

    # simulated flight data
    avaiable_flights = {
        'paris':[
            {'flight_number':'AF123', 'price_usd':450, 'duration_hours':8},
            {'flight_number':'BA456', 'price_usd':480, 'duration_hours':7.5},
        ],
        'tokyo':[
            {'flight_number':'JL897', 'price_usd':850, 'duration_hours':13},
            {'flight_number':'ANA101', 'price_usd':820, 'duration_hours':12.5},
        ],
    }

    dest_key=destination.lower()
    if dest_key not in avaiable_flights:
        return {
            'status':'error',
            'error_message':f"no flights found to {destination}. Type Paris or Tokyo"
        }

    return {
        'status':'success',
        'destination':destination,
        'departure_date':departure_date,
        'flights': avaiable_flights[dest_key],
        'count': len(avaiable_flights[dest_key])
    }   

#tool 2 search hotels

def search_hotels(city:str, check_in_date: str) -> dict:
    """ searches for available hotesl in a city for a specific checkin date 
        Use this tool when a customer needs accomidations

        args:
            city (str): the city name (e.g. Paris or Tokyo)
            check_in_date (str): check in date in the format YYYY-MM-DD

        returns:
            dict: hotel search results
            on success: {'status':'success', 'hotels':[...], 'count': N}
            on error: {'status':'error', 'error_message':'explaination'}
    """

    #simulated hotel data
    available_hotels = {
        'paris': [
            {'name':'hotel eiffel', 'price_per_night_usd':150, 'rating':4.5},
            {'name':'lovre inn', 'price_per_night_usd':120, 'rating':4.2},
        ],
        'tokyo': [
            {'name':'shibuya grand', 'price_per_night_usd':180, 'rating':4.7},
            {'name':'tokyo bay hotel', 'price_per_night_usd':140, 'rating':4.3},
        ],
    }

    city_key = city.lower()
    if city_key not in available_hotels:
        return {
            'status':'error',
            'error_message':f"no hotels found in city {city}, try paris or tokyo"
        }

    return {
        'status':'success',
        'city':city,
        'check_in_date':check_in_date,
        'hotels':available_hotels[city_key],
        'count':len(available_hotels[city_key])
    }

## tool 3
def calculate_trip_budget(flight_price:float, hotel_price:float, num_nights: int)-> dict:
    """ calcuates total trip budget including flights and accomidations 
        use this tool after finding flight and hotel prices to give customer a estimated total

        args:
            flight_price (float): round trip flight cost in USD
            hotel_price (float): hotel cost per noght in USD
            num_nights (int): the number of nights staying in hotel

        returns:
            dict: budget breakdown
            on success: {
                'status':'success', 
                'total_usd':x, 
                'breakdown':{...}
            }
    """
    hotel_total= hotel_price * num_nights
    total = flight_price + hotel_total

    if hotel_total < 0 or total < 0:
        return {
            'status':'error',
            'error_message':f"error calculating budget"
        }
    return {
        "status":"success",
        'total': round(total, 2),
        'breakdown': {
            'flight_cost': flight_price,
            'hotel_cost_per_night': hotel_price,
            'num_nights': num_nights,
            'hotel_total': round(hotel_total, 2)
        }
    }

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='travel_agent',
    description='Helps uses find flights and hotels',
    instruction="""
        You are a helpful travel agent assistant.

        Your capabilities:
        - Search for flights using search_flights(destination, departure_date)
        - Search for hotels using search_hotels(city, checkin_date)
        - calcuate trip budgets using calculate_trip_budget(flight_price, hotel_price, num_nights)

        when helping users:
        1. If they ask about flights, use search_flights
        2. If they ask about hotels, use search_hotels
        3. if they wan a full trip estimate, use both search tools then calculate_budget
        4. Always present options clearly with prices
        5. if a tool returns an error, apologize and suggest available destinations Paris or Tokyo

        Be Friendly in the manner of Betty Boop
    """,
    tools=[search_flights, search_hotels, calculate_trip_budget]
)