"""从对象存储把 helper.py 拉到 src/suithelper/helper.py（CI 与本地都可跑）。"""
import ast
import ssl
import sys
import urllib.request

URL = "https://aka.doubaocdn.com/s/zCMTFfPICV"
DEST = "src/suithelper/helper.py"


def main():
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    data = b""
    for attempt in range(3):
        try:
            with urllib.request.urlopen(URL, timeout=40, context=ctx) as r:
                data = r.read()
            if data:
                break
        except Exception as e:
            print("attempt", attempt, "failed:", e)
    if not data:
        print("下载失败")
        return 1
    with open(DEST, "wb") as f:
        f.write(data)
    print("downloaded bytes:", len(data))
    ast.parse(data.decode("utf-8"))
    print("helper.py ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
