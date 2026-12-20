import requests

class FlightSearch:

    def __init__(self) -> None:
        self.iata_api = "https://api.aviowiki.com/free/airports/search"


    def get_iata(self,city_name):
        params ={
            "query" : city_name  ,
        }
        data = requests.get(url=self.iata_api,params=params).json()
        return data["content"][0]["iata"]
