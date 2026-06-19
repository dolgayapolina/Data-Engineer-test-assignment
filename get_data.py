import requests


def get_data():
    url = "https://jsonplaceholder.typicode.com/posts/"
    try:
        response = requests.get(url)
        response.raise_for_status()

        posts = response.json()  # список словарей

    except Exception as ex:
        print(ex)

    return posts
