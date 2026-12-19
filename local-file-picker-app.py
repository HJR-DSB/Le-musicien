"""在本机启动文件选择网页，并自动用浏览器打开。"""

from __future__ import annotations

import http.server
import socket
import threading
import webbrowser
from pathlib import Path


HOST = "127.0.0.1"  # 只接受本机连接，不向局域网开放
PREFERRED_PORT = 8765
PAGE = Path(__file__).with_name("webui-file-picker-demo.html")


class AppHandler(http.server.BaseHTTPRequestHandler):
    """只返回这个应用自身的首页，不提供目录浏览。"""

    def do_GET(self) -> None:  # noqa: N802 - HTTP 方法名由标准库规定
        self._serve(body=True)

    def do_HEAD(self) -> None:  # noqa: N802
        # HEAD 只能返回响应头，回正文会让复用同一条连接的客户端读错位。
        self._serve(body=False)

    def _serve(self, *, body: bool) -> None:
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Not found")
            return

        try:
            content = PAGE.read_bytes()
        except OSError:
            # send_error 的 message 会写进状态行，只能用 latin-1；
            # 中文说明必须放在 explain 里，否则这里会抛 UnicodeEncodeError。
            self.send_error(500, "Internal Server Error", "无法读取网页文件")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if body:
            self.wfile.write(content)

    def log_message(self, format: str, *args: object) -> None:
        # 不输出每一次浏览器请求，保持窗口简洁。
        pass


def _port_in_use(port: int) -> bool:
    """探测本机端口上是否已有进程在监听。"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.settimeout(0.3)
        return probe.connect_ex((HOST, port)) == 0


def make_server() -> http.server.ThreadingHTTPServer:
    # Windows 的 SO_REUSEADDR 语义允许两个进程绑定同一端口，因此不能只靠
    # “绑定失败”来判断端口占用，否则会和占用方抢同一个端口。
    if not _port_in_use(PREFERRED_PORT):
        try:
            return http.server.ThreadingHTTPServer((HOST, PREFERRED_PORT), AppHandler)
        except OSError:
            # 探测之后又被别人抢走，就退回系统分配的端口。
            pass
    return http.server.ThreadingHTTPServer((HOST, 0), AppHandler)


def main() -> int:
    if not PAGE.is_file():
        print(f"找不到网页文件：{PAGE}")
        return 1

    server = make_server()
    port = server.server_address[1]
    url = f"http://{HOST}:{port}/"
    print("本地网页应用已启动")
    print(f"访问地址：{url}")
    print("按 Ctrl+C 可停止服务。")

    # 延迟打开浏览器，确保服务循环已经开始接受连接。
    timer = threading.Timer(0.15, webbrowser.open, args=(url,))
    timer.daemon = True
    timer.start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n应用已停止。")
    finally:
        timer.cancel()
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
