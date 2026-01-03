import requests

def fetch_fresh_joke():
    url = "https://api.freeapi.app/api/v1/public/randomjokes"
    response = requests.get(url)
    data = response.json()
    if data["success"] and "data" in data:
        joke = data["data"]["data"][1]["content"]
        return joke
    else:
        raise Exception("Api failed to fetch")
    

def main():
    try:
        content = fetch_fresh_joke()
        print(content)
    except Exception as e:
        print(str(e))


if __name__ == "__main__":
    main()