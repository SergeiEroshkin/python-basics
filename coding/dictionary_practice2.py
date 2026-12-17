"""List cities without a subway from a nested dictionary. O(n).

The original inspected values()[0], which depends on dict ordering;
reading the "Subway" key directly is correct and clear.
"""

city_dict = {
    "Moscow": {"population": 1000, "Subway": True},
    "EKB": {"population": 300, "Subway": False},
    "SPB": {"population": 200, "Subway": True},
    "Chekhov": {"population": 250, "Subway": False},
}


def cities_without_subway(dictionary):
    return [name for name, data in dictionary.items() if not data["Subway"]]


if __name__ == "__main__":
    for city in cities_without_subway(city_dict):
        print("City without Subway is {0}.".format(city))
