
import urllib.request
import json
from datetime import datetime

# API endpoint
url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"

# Fetch data from API
response = urllib.request.urlopen(url)

# Convert JSON response into Python data
data = json.loads(response.read().decode("utf-8"))

# Extract earthquake information
earthquakes = data["features"]

print("\n===== EARTHQUAKE TRACKER =====\n")

print("Total earthquakes today:", len(earthquakes))

# Display the latest 10 earthquakes
for earthquake in earthquakes[:10]:

    properties = earthquake["properties"]

    place = properties["place"]
    magnitude = properties["mag"]
    timestamp = properties["time"]

    date = datetime.fromtimestamp(timestamp / 1000)

    print("-----------------------------")
    print("Location:", place)
    print("Magnitude:", magnitude)
    print("Time:", date.strftime("%Y-%m-%d %H:%M:%S"))

print("\n===== END OF REPORT =====")
