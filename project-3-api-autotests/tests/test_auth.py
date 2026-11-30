import requests
response = requests.post("http://localhost:4000/api/v1/sandbox")
data = response.json()
print(data)
xsandkey = data['apiKey']
sandEmail = data['demoUser']['email']
sandPassword = data['demoUser']['password']

print(xsandkey)
print(sandEmail)
print(sandPassword)