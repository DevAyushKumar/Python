from bs4 import BeautifulSoup
'''Request module in Python:
The python Requests module is an HTTP library that enables developers to send HTTP requests in Python. This module enables you to send HTTP requests using Python code and makes it possible to interact with APIs and web services.

Installation:
pip install requests

Get Request:
Once you have installed the Request module, you can start using it to send HTTP requests. Here is a simple example that sends a GET request to the google homepage: '''
import requests
response = requests.get("https://www.google.com")
print(response.text)

'''Post request:
Here is anothr example that sends a POST request to a web service and includes a custom header:'''
import requests
url = "https://jsonplaceholder.typicode.com/posts"
'''In this example, we sent a POST request to a web service to authenticate a user. We include a custom user-agent header and a JSON payload with the user's credentials. 

bs4 module: 
There is another module cladded BeautifulSoup which is used for web scrapping in Python. I have personally used bs4 module to finish a lot of freelancing task'''

url1 = "https://www.codewithharry.com/blogpost/django-cheatsheet/"
r = requests.get(url1)

soup = BeautifulSoup(r.text, 'html.parser')

for heading in soup.find_all("h2"):
    print(heading)