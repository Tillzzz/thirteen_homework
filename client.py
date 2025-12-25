import asyncio
import threading
import tkinter as tk
from tkhtmlview import HTMLLabel

HOST = "127.0.0.1"
PORT = 9000

async def http_get(path: str) -> str:
    reader, writer = await asyncio.open_connection(HOST, PORT)
    request = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {HOST}:{PORT}\r\n"
        "Connection: close\r\n\r\n"
    )
    writer.write(request.encode())
    await writer.drain()
    data = b""
    while True:
        chunk = await reader.read(1024)
        if not chunk:
            break
        data += chunk
    writer.close()
    await writer.wait_closed()
    return data.decode(errors="replace")

def ex_html(response: str) -> str:
    return response.split("\r\n\r\n", 1)[1]
#графічний інтерфейс
root = tk.Tk()
root.withdraw()

def open_html(html: str):
    win = tk.Toplevel()
    win.title("HTML Viewer")
    win.geometry("800x600")
    html_label = HTMLLabel(win, html=html)
    html_label.pack(fill="both", expand=True)

#консоль
async def console_loop():
    loop = asyncio.get_event_loop()
    print("введіть шлях (/hello або /world). exit — вихід")
    while True:
        path = await loop.run_in_executor(None, input, "URL: ")
        if path.lower() == "exit":
            break
        response = await http_get(path)
        html = ex_html(response)
        #відкрити нове вікно
        root.after(0, open_html, html)

def start_asyncio():
    asyncio.run(console_loop())

if __name__ == "__main__":
    threading.Thread(target=start_asyncio, daemon=True).start()
    root.mainloop()
