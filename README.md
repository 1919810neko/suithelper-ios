# suithelper-ios

B站装扮助手 iOS 版。外壳是 Briefcase + Toga，界面跑在应用内置的 WKWebView 里，核心逻辑与安卓版同一份 `helper.py`（13 个接口一条没裁）。

## 目录

```
src/suithelper/
├── app.py        Toga 外壳：起服务 + WebView
├── server.py     只监听 127.0.0.1 的本地服务启动器
├── helper.py     核心逻辑（构建时由 CI 拉取，见 workflow）
└── __main__.py   入口
```

`helper.py` 体积约 39KB，为了能用 API 推送，改由 workflow 第一步从对象存储下载并做语法校验。要在本地完整跑，把它放回 `src/suithelper/helper.py` 即可。

## 编译

push 到 main 会自动触发，也可以手动点：Actions → `Build iOS IPA` → Run workflow。

产物两处：Actions 的 Artifacts（保留 7 天），以及同名 Release（附件永久保留）。

## 装到 iPhone

- **iOS ≤ 17.0**：TrollStore 直接装，永久有效，不签名
- **iOS ≥ 17.0.1**：Sideloadly / AltStore 用 Apple ID 签，7 天续一次

细节见随包的 `方案A-iOS17.0及以下-免签名.md` 与 `方案B-iOS17.0.1及以上-需签名.md`。
