import toga
from toga.style import Pack

from .server import boot_server


class SuitHelper(toga.App):
    def startup(self):
        self._srv = None
        self._srv, url = boot_server()

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.webview = toga.WebView(style=Pack(flex=1))
        self.webview.url = url
        self.main_window.content = self.webview
        self.main_window.show()

    def on_exit(self):
        try:
            if self._srv is not None:
                self._srv.shutdown()
        except Exception:
            pass
        return True


def main():
    return SuitHelper("B站装扮助手", "com.bili.suithelper")
