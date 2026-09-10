import requests
import json

def get_weather(city_name, api_key):
    """Fetch weather data for a given city"""
    base_url = "https://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city_name}&appid={api_key}"
    
    try:
        response = requests.get(complete_url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            # Extract weather information
            main = data['main']
            weather = data['weather'][0]
            
            # Convert temperature from Kelvin to Celsius
            temp_celsius = main['temp'] - 273.15
            feels_like_celsius = main['feels_like'] - 273.15
            
            weather_info = {
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': round(temp_celsius, 1),
                'feels_like': round(feels_like_celsius, 1),
                'humidity': main['humidity'],
                'pressure': main['pressure'],
                'description': weather['description'].title(),
                'visibility': data.get('visibility', 'N/A')
            }
            
            return weather_info
            
        elif response.status_code == 404:
            return {"error": "City not found"}
        else:
            return {"error": f"API error: {response.status_code}"}
            
    except requests.exceptions.Timeout:
        return {"error": "Request timeout"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

# Usage example
city = "Nairobi"
api_key = "91becc71d38a2edf079a28e1f8b9529d"  # Replace with your actual API key

result = get_weather(city, api_key)

if 'error' in result:
    print(f"Error: {result['error']}")
else:
    print(f"\n{'='*40}")
    print(f"Weather in {result['city']}, {result['country']}")
    print(f"{'='*40}")
    print(f"Temperature: {result['temperature']}°C")
    print(f"Feels like: {result['feels_like']}°C")
    print(f"Humidity: {result['humidity']}%")
    print(f"Pressure: {result['pressure']} hPa")
    print(f"Description: {result['description']}")
    print(f"Visibility: {result['visibility']} meters")