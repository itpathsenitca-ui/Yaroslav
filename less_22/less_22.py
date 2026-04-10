import random,time
import requests
urlMockApi="https://697f2921d1548030ab654ba0.mockapi.io/eroslav"
lors=["red","green","blue"]
colors= ["red","green","blue"]
for i in range(0,50):
    time.sleep(1)
    timer=random.randint(100,2000)
    color=random.randint(0,2)
    data=requests.post(urlMockApi,
                     json={"timer":timer,  "color":colors[color]})