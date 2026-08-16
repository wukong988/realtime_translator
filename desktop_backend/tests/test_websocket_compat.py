from core.websocket_compat import websocket_headers_kwargs


def test_uses_extra_headers_for_websockets_13_style_connect():
    def legacy_connect(*, extra_headers=None, **kwargs):
        return None

    headers = {"X-Test": "value"}

    assert websocket_headers_kwargs(headers, legacy_connect) == {
        "extra_headers": headers,
    }


def test_uses_additional_headers_for_websockets_14_style_connect():
    def modern_connect(*, additional_headers=None, **kwargs):
        return None

    headers = {"X-Test": "value"}

    assert websocket_headers_kwargs(headers, modern_connect) == {
        "additional_headers": headers,
    }
