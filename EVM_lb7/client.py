import http.client
import json


def do_request(url):
    conn = http.client.HTTPConnection("127.0.0.1", 8000)
    conn.request("GET", url)
    response = conn.getresponse()
    print(f"=== Запрос: GET {url} ===")
    print(f"Статус-код: {response.status} {response.reason}")
    data = response.read()
    if data:
        content_type = response.getheader("Content-Type", "")
        if "application/json" in content_type:
            print("JSON ответ:", json.loads(data.decode("utf-8")))
        else:
            print("Ответ:", data.decode("utf-8"))
    conn.close()


if __name__ == "__main__":
    do_request("/")
    do_request("/status")
    do_request("/data")
    do_request("/nonexistent")