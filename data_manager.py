import requests
import pprint


class DataManager:
    def __init__(self) -> None:
        self.SHEETY_URL = "https://api.sheety.co/{API KEY}/copyOfFlightDeals/prices"
    
    def read_data(self):
        return requests.get(url=self.SHEETY_URL).json()


    def update_sheet(self,id,iata_code):
        UPDATE_URL = f"https://api.sheety.co/{API KEY}/copyOfFlightDeals/prices/{id}"
        PARAMS = {
            "price" :{
                "iataCode" : f"{iata_code}"
            }
        }
        requests.put(url=UPDATE_URL,json=PARAMS)
