import requests
query = input("Enter your intrested type news you want :--")
api = "pub_c2f7d32d79a4461c84bded50200f938b"
url= f"https://newsdata.io/api/1/latest?apikey={api}&q={query}"
print(url)
r = requests.get(url)
data= r.json()
results = data["results"]
index = 0
for result in results:
    print(index + 1,result["title"])
    print(result["link"])
    print("*******************************************")
    index += 1
