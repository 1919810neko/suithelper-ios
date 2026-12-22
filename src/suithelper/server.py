"""把 helper 的本地 HTTP 服务拉起来，供内置浏览器加载。

单独一个模块，方便在没有 GUI 环境时直接 import 测试（不需要 toga）。
"""
import threading

from . import helper


def boot_server(host="127.0.0.1", start_port=None):
    """启动只监听本机回环地址的服务，返回 (server, base_url)。"""
    port = helper.free_port(start_port) if start_port else helper.free_port()
    srv = helper.ThreadingHTTPServer((host, port), helper.H)
    srv.daemon_threads = True
    t = threading.Thread(target=srv.serve_forever, daemon=True, name="suithelper-http")
    t.start()
    return srv, f"http://{host}:{port}"
