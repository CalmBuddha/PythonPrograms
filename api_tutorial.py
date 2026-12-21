
# Python requests library: 
# https://drive.google.com/file/d/1rkzIUPVvUkEaLUqZv6MGOM7pVp55Zu5_/view?usp=sharing

# ======================================================================

import requests
from requests import exceptions as err
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from io import BytesIO
from pprint import pprint

"""
# GET a todo

# Define the API endpoint
url = "https://jsonplaceholder.typicode.com/todos/1"

# Send a GET request with a 15-second timeout
response = requests.get(url, timeout=15)

# Display the HTTP status code
print(f"Status Code: {response.status_code}")

# Raise an HTTPError for client (4xx) or server (5xx) errors
response.raise_for_status()

# Convert the JSON-formatted string response into a Python object
task = response.json()

# Display the complete task
print(f"Task: {task}")

# Extract and display specific fields
print(f"User ID: {task.get('userId')}")
print(f"Title: {task.get('title')}")
"""
# ======================================================================
""" 
# Inspect request and response message

url = "https://jsonplaceholder.typicode.com/todos/1"

r = requests.get(url, timeout=15)
r.raise_for_status()  

print("Request HTTP method: ", r.request.method)  # GET
print("Requested url: ", r.request.url)           # https://jsonplaceholder.typicode.com/todos/1
print("Final url:", r.url)                        # https://jsonplaceholder.typicode.com/todos/1

print("\n\nRequest HTTP headers information:")
for k, v in r.request.headers.items():
    print(f"{k}:{v}")
    
print("\n\nResponse HTTP headers information:")
for k, v in r.headers.items():
    print(f"{k}:{v}")

print("\n")

# Display specific information from response HTTP header 
print(r.headers.get("Content-Type", "unknown"))  # application/json; charset=utf-8 

# Response body as bytes
print(type(r.content).__name__)  # bytes

# Response body as text 
print(type(r.text).__name__)  # str

task = r.json()
print(type(task).__name__)               # dict
print(type(task['completed']).__name__)  # bool
 """
# ======================================================================
"""
# Working with json

raw = '{ "user":{"name":"Ale"}, "numbers":[5, 8, 9] }'
data = json.loads(raw)                  # Convert JSON-formatted string into Python object
print(type(data).__name__)              # dict
print(data.get("user").get("name"))     # Ale
print(data.get("numbers")[1])           # 8
print(json.dumps(data))                 # {"user": {"name": "Ale"}, "numbers": [5, 8, 9]}
"""
# ======================================================================
""" 
# HTTP Errors

url = "https://jsonplaceholder.typicode.com/todos/999999"
missing = requests.get(url, timeout=15)
print(missing.status_code, "|", missing.json())

try:
    missing.raise_for_status()
except requests.exceptions.HTTPError:
    print("The task could not be retrieved.")

empty = requests.get("https://httpbin.org/status/204", timeout=15)
empty.raise_for_status()
print(empty.status_code, "|", len(empty.content))
 """
# ======================================================================
"""
# Filter a collection

url = "https://jsonplaceholder.typicode.com/todos"
filter = {"userId":1}
headers = {"Accept":"application/json"}

r = requests.get(url, params=filter, headers=headers, timeout=15)
print(r.url)                        
print(r.request.headers)  

r.raise_for_status()
tasks = r.json()
print(tasks)

unfinished = [task for task in tasks if not task.get("completed")]
print("Total:", len(tasks))
print("Unfinished:", len(unfinished))

for task in unfinished[:3]:
    print(task.get("id"), task.get("title"))
"""
# ======================================================================
"""
# URL encoding

parameters = {"q": "tea & coffee", "page":2}
draft = requests.Request("GET", "https://example.org/search", params=parameters)
ready = draft.prepare()
print(ready.url)
"""
# ======================================================================
"""
# POST a new post

url = "https://jsonplaceholder.typicode.com/posts"
post = {"userId": 1, "title": "POST test", "body": "lorem ipsum"}
r = requests.post(url, json=post, timeout=15)

r.raise_for_status()
created = r.json()
print(created)

print(r.request.headers["Content-Type"])
print("Status code:", r.status_code)  # 201
print("id:", created.get("id"))
"""
# ======================================================================
"""

# PUT a complete replacement

url = "https://jsonplaceholder.typicode.com/posts/1"
replacement = {"userId": 1, "id": 1, "title": "New Title", "body": "New Body"}
r = requests.put(url, json=replacement, timeout=15)

r.raise_for_status()
task = r.json()
print(task)
print("Status code:", r.status_code)  # 200
"""
# ======================================================================
"""

# PATCH one field

url = "https://jsonplaceholder.typicode.com/posts/1"
change = {"body": "Change just the body"}
r = requests.patch(url, json=change, timeout=15)

r.raise_for_status()
task = r.json()
print(task)
print("Status code:", r.status_code) # 200
print(task.get("body")) 
"""
# ======================================================================
"""
# DELETE the post

# Delete is idempotent means performing the same operation multiple times
# produces the same intended effect as performing it once.

# Status code:
# 200 - Deletion succeeded, and the server may return response data
# 202 - Deletion request was accepted, but processing may still be pending
# 204 - Deletion succeeded, and there is no response body

# Code explanation:
# https://drive.google.com/file/d/1EkHkjiYmz0BOJq55A4hHEhg4K5le8T6Q/view?usp=sharing

url = "https://jsonplaceholder.typicode.com/posts/1"
r = requests.delete(url, timeout=15)

r.raise_for_status()
print("Status code:", r.status_code)  # 200

if r.status_code != 204 and r.content:
    print(r.text) 
"""
# ======================================================================
"""
# Choose right place for data

url = "https://httpbin.org/post"
fields = {"topic": "REST API"}

# Send form with fields to server
r = requests.post(url, data=fields, params={"source":"api_tutorial"}, timeout=15)
# r = requests.post(url, json=fields, params={"source":"api_tutorial"}, timeout=15)

r.raise_for_status()
echo = r.json()

print()

for k, v in echo.items():
    print(f"{k}:{v}")

print()

print(r.request.headers.get("Content-Type"))  # application/x-www-form-urlencoded
print(r.request.body)                         # topic=REST+API
print(echo.get("form"))                       # {'topic': 'REST API'}
print(echo.get("json"))                       # None
print(echo.get("args"))                       # {"source":"api_tutorial"}
"""
# ======================================================================
"""
# Basic authentication

url = "https://httpbin.org/basic-auth/user/pass"
r = requests.get(url, auth=("user", "pass"), timeout=15)

r.raise_for_status()
task = r.json()
print("Authenticated:", task.get("authenticated"))
"""
# ======================================================================
"""
# Get API key from environment variable

key = os.getenv("DUMMY_API_KEY", "default")
headers = {"X-API-Key": key}

draft = requests.Request("GET", "https://example.org/items", headers=headers)
ready = draft.prepare()
print("X-API-Key" in ready.headers)  # True
print(ready.headers)                 # {'X-API-Key': '53424633-5532-493d-88ea-5d207c231ffa'}               
print(ready.url)                     # https://example.org/items       
"""
# ======================================================================
"""
# Git login using API key

# Get token from system environment variable
token = os.getenv("git-api-key")
if not token:
    raise ValueError("Set GITHUB_TOKEN before calling github_login().")

url = "https://api.github.com/user"
headers = {"Authorization": f"Bearer {token}"}
r = requests.get(url, headers=headers, allow_redirects=False, timeout=15)

r.raise_for_status()
if r.status_code != 200:
    raise ValueError("Unexpected GitHub response.")

print("Request HTTP headers information:")
for k, v in r.request.headers.items():
    print(f"{k}: {v}")

print("\n\nFinal Url:", r.request.url)
    
print("\n\nResponse HTTP headers information:")
for k, v in r.headers.items():
    print(f"{k}: {v}")
"""
# ======================================================================
"""
# Exception handling
# timeout=(connect_timeout, read_timeout)

def show_task(task_id):
    try:
        url = f"https://jsonplaceholder.typicode.com/todos/{task_id}"
        # url = "https://httpbin.org/status/204"
        r = requests.get(url, timeout=(5, 15))
    
        if r.status_code == 404:
            print(f"Task {task_id} was not found.")
            return
    
        r.raise_for_status()
        task = r.json()
        if not isinstance(task, dict) or not isinstance(task.get("title"), str):
            print("The reply has no usable title.")
            return
        print(task.get("title"))

    except err.Timeout:
        print("The service took too long to respond.")
    except err.ConnectionError:
        print("Could not connect. Check the network and service address.")
    except err.HTTPError as exc:
        print("HTTP error", exc.response.status_code)
    except err.JSONDecodeError:
        print("Expected JSON but received an empty or invalid body.")
    except err.RequestException:
        print("Another request problem prevented the lookup.")
        
show_task(1)
show_task(999999)
"""
# ======================================================================
""" 
# Download image file in chunks

# Code explaination: 
# https://drive.google.com/file/d/1SgCXQZ7yqP2ondOw634r4emRqB8EdbP3/view?usp=sharing

url = "https://httpbin.org/image/png"

# with automatically manages and closes response 
with requests.get(url, stream=True, timeout=(5, 15)) as r:
    r.raise_for_status()

    # Check whether image is received in response body
    media_type = r.headers.get("Content-Type", "").split(";")[0].strip().lower()
    if media_type != "image/png":
        raise ValueError("Expected a PNG image.")

    # Create file and store image in it
    with NamedTemporaryFile(dir="./API", suffix=".png", delete=False) as file:
        path = Path(file.name)
        for chunk in r.iter_content(chunk_size=8192):
            if chunk:
                file.write(chunk)

print(path.name, "downloaded")
print("File contain data? ", path.stat().st_size > 0)        
 """
# ======================================================================
""" 
# Upload file to server

# Code explanation:
# https://drive.google.com/file/d/1q7na2oaEvxMeEJVPdMsrqcuVizzXFZqH/view?usp=sharing

url = "https://httpbin.org/post"

with BytesIO(b'Sun is rising.') as note:
    files = {"file": ("note.txt", note, "text/plain")}
    data = {"color": "orange"}
    r = requests.post(url, files=files, data=data, timeout=15)

    r.raise_for_status()

    echo = r.json()
    for k, v in echo.items():
        print(f"{k}: {v}")

    print()
    
    print(echo.get("files").get("file"))
    print(echo.get("form").get("color"))
 """
# ======================================================================
""" 
# Sessions and cookies

# Code explaination:
# https://drive.google.com/file/d/1Me24iuZdfDBjmS9uzs5e9fBTvhr47KfK/view?usp=sharing

with requests.Session() as session:
    session.headers.update({"Accept": "application/json"})

    r1 = session.get("https://httpbin.org/cookies/set/theme/dark", timeout=15)
    r1.raise_for_status()
    print(r1.json())  # {'cookies': {'theme': 'dark'}}
    print(r1.url)     # https://httpbin.org/cookies

    print(session.cookies.get("theme"))  # dark 

    r2 = session.get("https://httpbin.org/cookies", timeout=15)
    r2.raise_for_status()
    print(r2.json().get("cookies").get("theme"))  # dark
    print(r2.request.headers.get("Accept"))       # application/json
 """
# ======================================================================
""" 
url = "https://geocoding-api.open-meteo.com/v1/search"
parameters = {"name": "Ahmedabad", "count": 5 , "language": "en"}

r = requests.get(url, params=parameters, timeout=(5, 15))
r.raise_for_status()
data = r.json()

matches = data.get("results", "")
if matches:
    for place in matches:
        print(place.get("name"), ",", place.get("admin1"), ",", place.get("country"))

# for key, value in data.items():
#     if isinstance(value, list):
#         print(key.upper())
#         for val in value:
#             print("\n")
#             for k, v in val.items():
#                 print(f"{k}: {v}")
#         continue    
#     print(f"{key}: {value}")
 """
# ======================================================================
""" 
# Weather report mini project

SEARCH = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST = "https://api.open-meteo.com/v1/forecast"


# Session sends HTTPs requests
# Return JSON object or error
def get_object(session, url, params):
    response = session.get(url, params=params, timeout=(5, 15))
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object.")
    return data


# Fetch weather report
# Return weather report or error
def weather_report(session, city):
    query = {"name": city, "count": 1, "language": "en"}
    search = get_object(session, SEARCH, query)
    
    matches = search.get("results", [])
    if not isinstance(matches, list):
        raise ValueError("Expected list of places.")
    if not matches:
        return f"No match for {city}. Check the spelling or try nearby city."

    place = matches[0]
    fields = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,relative_humidity_2m",
        "timezone": "auto",
    }
    report = get_object(session, FORECAST, fields)

    now = report.get("current")
    units = report.get("current_units")
    temp = now.get("temperature_2m")
    humidity = now.get("relative_humidity_2m")

    if temp is None or humidity is None:
        return "The weather service has incomplete data for this place."

    location = ', '.join(part for part in 
                         (place.get("name"), place.get("country")) if part)
    return (
        f"{location} | {now.get("time")} ({report.get("timezone")})\n"
        f"Temperature: {temp}{units.get("temperature_2m")}\n"
        f"Relative humidity: {humidity}{units.get("relative_humidity_2m")}"
    )


# Display weather report
def weather_show(city):
    try:
        with requests.Session() as session:
            session.headers.update({"Accept": "application/json"})
            print(weather_report(session, city))
    except err.Timeout:
        print("The service took too long. Try again later.")
    except err.ConnectionError:
        print("Could not connect. Check the network and try again.")
    except err.HTTPError as exc:
        code = exc.response.status_code
        if code == 429:
            print("Rate limit reached. Wait before trying again.")
        else:
            print(f"Weather lookup failed with HTTP {code}.")
    except err.JSONDecodeError:
        print("The service returned an empty or invalid JSON response.")
    except err.RequestException:
        print("The request could not be completed.")
    except ValueError as exc:
        print(exc)
    except (KeyError, TypeError):
        print("The service returned data in an unexpected format.")
    print("Weather by Open-Meteo (https://open-meteo.com/) | Places by GeoNames")

weather_show("Pokhara")
 """



