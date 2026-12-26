"""从对象存储把 helper.py 与应用图标拉到工程内（CI 与本地都可跑）。"""
import ast
import os
import ssl
import sys
import urllib.request

FILES = [
    # (url, dest, 最小字节数)
    ("https://aka.doubaocdn.com/s/Pc7Kjl5kQo", "src/suithelper/helper.py", 60000),
    ("https://aka.doubaocdn.com/s/8XSb4oHBpX", "src/suithelper/resources/suithelper.png", 100000),
]

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def fetch(url, attempts=4):
    data = b""
    for i in range(attempts):
        try:
            with urllib.request.urlopen(url, timeout=60, context=CTX) as r:
                data = r.read()
            if data:
                return data
        except Exception as e:
            print("attempt", i, "failed:", e)
    return data


def main():
    for url, dest, min_bytes in FILES:
        data = fetch(url)
        if len(data) < min_bytes:
            print("下载失败或内容过小:", dest, len(data))
            return 1
        d = os.path.dirname(dest)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(dest, "wb") as f:
            f.write(data)
        print("saved", dest, len(data), "bytes")

    # 校验：helper.py 能解析；图标是 PNG 且为方图
    with open("src/suithelper/helper.py", "rb") as f:
        ast.parse(f.read().decode("utf-8"))
    print("helper.py ok")

    png = "src/suithelper/resources/suithelper.png"
    with open(png, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("图标不是合法 PNG")
        return 1
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    print("icon", w, "x", h)
    if w != h:
        print("图标必须是正方形")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
