"""从对象存储拉 helper.py 与图标到工程目录（CI 与本地都可跑）。"""
import ast
import ssl
import sys
import urllib.request

FILES = [
    ("https://aka.doubaocdn.com/s/Pc7Kjl5kQo", "src/suithelper/helper.py"),
    ("https://aka.doubaocdn.com/s/8XSb4oHBpX", "src/suithelper/resources/suithelper.png"),
]


def fetch(url):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60, context=ctx) as r:
                data = r.read()
            if data:
                return data
        except Exception as e:
            print("attempt", attempt, "failed:", e)
    return b""


def main():
    for url, dest in FILES:
        data = fetch(url)
        if not data:
            print("下载失败:", dest)
            return 1
        with open(dest, "wb") as f:
            f.write(data)
        print(dest, "bytes:", len(data))
        if dest.endswith(".py"):
            ast.parse(data.decode("utf-8"))
            print("  helper.py 语法 ok")
        elif dest.endswith(".png"):
            assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a png"
            print("  png 签名 ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
