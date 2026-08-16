"""WebSocket 库版本兼容辅助。"""

import inspect
from typing import Any, Callable, Mapping


def websocket_headers_kwargs(
    headers: Mapping[str, str],
    connect: Callable[..., Any],
) -> dict[str, Mapping[str, str]]:
    """为当前 websockets.connect 版本生成正确的请求头参数。

    websockets 13 及更早版本使用 ``extra_headers``，14+ 改为
    ``additional_headers``。构建包当前固定使用 13.1，因此不能把新版参数
    直接透传到旧版连接实现。
    """
    try:
        parameters = inspect.signature(connect).parameters
    except (TypeError, ValueError):
        # 无法获取签名时保守地使用打包依赖 websockets 13.1 的参数名。
        return {"extra_headers": headers}

    if "additional_headers" in parameters:
        return {"additional_headers": headers}
    return {"extra_headers": headers}
