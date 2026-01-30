import requests

ENPOINT = "https://todo.pixegami.io/"


# Print the response
response = requests.get(ENPOINT)
print(response)

# Print response content
data = response.json()
print(data)

# print response status code
status_code = response.status_code
print(status_code)










