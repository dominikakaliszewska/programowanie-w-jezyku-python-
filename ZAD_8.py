from typing import List, Optional
import requests
import argparse


class Brewery:
    def __init__(
            self,
            id: str,
            name: str,
            brewery_type: str,
            city: str,
            state: Optional[str],
            country: str,
            website_url: Optional[str]
    ):
        self.id = id
        self.name = name
        self.brewery_type = brewery_type
        self.city = city
        self.state = state
        self.country = country
        self.website_url = website_url

    def __str__(self) -> str:
        miejsce = f"{self.city}, {self.state or 'Brak stanu'}"
        return f"Browar: {self.name} | Typ: {self.brewery_type} | Lokalizacja: {miejsce} | WWW: {self.website_url}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--city", type=str)
    args = parser.parse_args()

    url = "https://api.openbrewerydb.org/v1/breweries?per_page=20"
    if args.city:
        url += f"&by_city={args.city.replace(' ', '_')}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        breweries: List[Brewery] = []
        for b in data:
            obj = Brewery(
                id=b["id"],
                name=b["name"],
                brewery_type=b["brewery_type"],
                city=b["city"],
                state=b.get("state"),
                country=b["country"],
                website_url=b.get("website_url")
            )
            breweries.append(obj)

        if not breweries:
            print("Nie znaleziono browarów.")
        else:
            for brewery in breweries:
                print(brewery)
    else:
        print(f"Błąd: {response.status_code}")


if __name__ == "__main__":
    main()

