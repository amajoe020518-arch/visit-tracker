from tracker import get_client, record_visit

def test_record_visit_counts_up():
    client = get_client()
    client.hdel("visits", "/test")
    assert record_visit(client, "/test") == 1
    assert record_visit(client, "/test") == 2
