import requests

base_url = "http://jsonplaceholder.typicode.com"

# 1. GET-запрос существующего ресурса
print("=== 1. GET-запрос ===")
res_get = requests.get(f"{base_url}/posts/1")
print("Статус-код:", res_get.status_code)
print("Сырое тело ответа (text):")
print(res_get.text)
data = res_get.json()
print("Ключи JSON:", list(data.keys()))

# 2. GET-запрос несуществующего ресурса (обработка 404)
print("\n=== 2. Запрос несуществующего поста (404) ===")
res_404 = requests.get(f"{base_url}/posts/999999")
print("Статус-код:", res_404.status_code)
if res_404.status_code == 404:
    print("Пост не найден")
else:
    print(res_404.text)

# 3. POST-запрос (передача JSON в теле)
print("\n=== 3. POST-запрос ===")
new_post = {
    "title": "Lab 7 HTTP",
    "body": "Test POST request from Python",
    "userId": 1
}
res_post = requests.post(f"{base_url}/posts", json=new_post)
print("Статус-код:", res_post.status_code)
print("Ответ сервера:")
print(res_post.text)