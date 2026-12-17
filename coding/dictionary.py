"""Answer questions about a nested dictionary of cities.

The original hard-coded exactly three cities and could return None on
ties; these versions work for any number of cities in O(n).
"""

my_dict = {
    "city1": {"city": "Appletown", "population": 1324, "asl": True},
    "city2": {"city": "Banana Height", "population": 324, "asl": True},
    "city3": {"city": "Cherry Grove", "population": 324, "asl": False},
}


def largest_city(dictionary):
    """Name of the city with the longest name."""
    return max(dictionary.values(), key=lambda city: len(city["city"]))["city"]


def cities_population(dictionary):
    """Total population of all cities."""
    return sum(city["population"] for city in dictionary.values())


def lowest_population(dictionary):
    """Name(s) of the city/cities with the smallest population."""
    smallest = min(city["population"] for city in dictionary.values())
    names = [city["city"] for city in dictionary.values()
             if city["population"] == smallest]
    return names[0] if len(names) == 1 else tuple(names)


if __name__ == "__main__":
    print(largest_city(my_dict))
    print(cities_population(my_dict))
    print(lowest_population(my_dict))
