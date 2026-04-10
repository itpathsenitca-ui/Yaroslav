import requests
def universities():
    try:
        data = requests.get("http://universities.hipolabs.com/search?country=Kazakhstan")
        print(data)
        if data.status_code == 200:
            result = data.json()

            return result
        else:

            return []
    except requests.exceptions.RequestException as e:
        return[]

print(universities())

data = universities()
print (data)
everyToken (data)