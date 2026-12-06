from request_sentinal.proxy_manager import ProxyManager

def test_proxy_manager():
    proxies = [
        "http://proxy1.com",
        "http://proxy2.com"
    ]

    manager = ProxyManager(proxies)
    selected_proxy = manager.get_proxy()

    assert selected_proxy in proxies
    assert selected_proxy is not None
