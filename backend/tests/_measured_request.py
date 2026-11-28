from time import perf_counter


def measured_request(client, method, path, limit, **kwargs):
    start = perf_counter()
    response = client.request(method, path, **kwargs)
    elapsed = perf_counter() - start
    print(f"{method} {path}: {elapsed:.3f} s (límite {limit} s)")
    assert response.status_code == 200, response.text
    assert elapsed < limit, f"{elapsed:.3f} s supera el límite de {limit} s"
    return response.json()
