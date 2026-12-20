import data_manager 
import flight_search 

##-----------------instances--------------------##

data_manager_instance = data_manager.DataManager()
flight_search_instance = flight_search.FlightSearch()


##-----------------code--------------------##

sheet_data = data_manager_instance.read_data()
for a in range(len(sheet_data["prices"])):
    if sheet_data["prices"][a]["iataCode"] =="":
        city_iata = flight_search_instance.get_iata(city_name = sheet_data["prices"][a]["city"])
        data_manager_instance.update_sheet(id=sheet_data["prices"][a]["id"],iata_code=city_iata)
    else:
        pass
