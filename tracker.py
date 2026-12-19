import redis

def get_client():
    return redis.Redis(host="redis", port=6379, decode_responses=True)

def record_visit(client, page):
    return client.hincrby("visits", page, 1)

if __name__ == "__main__":
    client = get_client()
    for page in ["/home", "/pricing", "/home"]:
        print(page, record_visit(client, page))
    print(client.hgetall("vsits"))