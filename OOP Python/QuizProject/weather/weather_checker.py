pip install scheduler requests pandas
import os
import requests as rq
from scheduler import Scheduler
import datetime as dt
import pandas as pd

class WeatherFetcher:
    def __init__(self, url, username, password):
        self.url = self.create_url(url, username, password)
        self._data = None
        
    @staticmethod
    def create_url(url, username, password):
        return url.replace("USER", username).replace("PASSWORD", password)
    
    @property
    def raw_data(self):
        if self._data is None:
            response = rq.get(self.url)
            self._data = response.json()
        return self._data
    
    @property
    def cleaned_data(self):
        if self.raw_data:
            return self.raw_data["data"][0]["coordinates"][0]["dates"]
        return []

class DataStorage:
    def __init__(self, name_prefix):
        self.name_prefix = name_prefix
        
    def create_dataframe(self, data):
        return pd.Dataframe(data)
    
    def write_dframe_to_file(self, dataframe: pd.DataFrame, count: int):
        filename = f"{self.name_prefix}_{count}.csv"
        dataframe.to_csv(filename, index=False)
            

class WeatherScheduler:
    name_prefix = "my_records"
    def __init__(self, seconds, weather_details: list[str]):
        self.schedule = Scheduler()
        self.schedule.cyclic(dt.timedelta(seconds=3), self.orchestrate) # every 3 secs, run self.orchstrate
        self.weather_instance = WeatherFetcher(*weather_details)
        self.data_storage = DataStorage(WeatherScheduler.name_prefix)
        self.count = 1
        
    def orchestrate(self):
        data = self.weather_instance.cleaned_data
        dataframe = self.data_storage.create_dataframe(data)
        self.data_storage.write_dframe_to_file(dataframe, self.count)
        self.count += 1
        
    def run(self):
        while True: # acts as a loop, which makes the process repeat itself over again
            self.schedule.exec_jobs()
            
#-------------------------------------------------------------------------------------------------------------------
# configs
#-------------------------------------------------------------------------------------------------------------------
username = "fedex_obey_peace"
password = "BKGbF9d6634UL8046TXk"
url = f"https://USER:PASSWORD@api.meteomatics.com/yesterdayT00:00Z--todayT12:00Z:PT3H/T_2m:C/53.4084,2.99164/json"

weather_instance = WeatherFetcher(url, username, password)
print(weather_instance.raw_data)

weather_instance = WeatherScheduler(3, [username, password]).run()


