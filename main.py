"""Perencana rute pelayaran kapal pesiar antar pelabuhan."""
from math import radians, sin, cos, asin, sqrt

PORTS = {
    "Jakarta": (-6.104, 106.880), "Surabaya": (-7.222, 112.723),
    "Bali": (-8.740, 115.210), "Makassar": (-5.135, 119.405),
    "Singapore": (1.264, 103.820),
}

def haversine_km(a, b):
    lat1, lon1, lat2, lon2 = map(radians, (*a, *b))
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    return 2 * 6371 * asin(sqrt(h))

def plan(route, speed_knots=20):
    total = 0
    for start, end in zip(route, route[1:]):
        km = haversine_km(PORTS[start], PORTS[end])
        hours = km / (speed_knots * 1.852)
        total += km
        print(f"{start} -> {end}: {km:,.0f} km, sekitar {hours:.1f} jam")
    print(f"Total rute: {total:,.0f} km")

if __name__ == "__main__":
    plan(["Jakarta", "Surabaya", "Bali", "Makassar"])
