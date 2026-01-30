import requests

class ApiClient:  
    def __init__(self, base_url, timout=20):
        self.base_url = base_url
        self.timeout = timout


    def get(self, path):
        response = requests.get(self.base_url + path, timeout=self.timeout)
        return response

    def post(self, path, json):
        response = requests.post(self.base_url + path, json=json, timeout=self.timeout)
        return response