import json
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer


class RequestHandler(BaseHTTPRequestHandler):

  def do_OPTIONS(self):
    # 處理前端 CORS 預檢請求
    self.send_response(200)
    self.send_header('Access-Control-Allow-Origin', '*')
    self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
    self.send_header('Access-Control-Allow-Headers', 'Content-Type')
    self.end_headers()

  def do_POST(self):
    if self.path == '/open_search':
      content_length = int(self.headers['Content-Length'])
      post_data = self.rfile.read(content_length)
      data = json.loads(post_data.decode('utf-8'))

      search_id = data.get('id')
      item_class = data.get('class')
      search_url = data.get('url')

      print(f'[{search_id}] 偵測到物品：{item_class} -> 開啟搜尋：{search_url}')

      # 使用 Python 內建 webbrowser 開啟搜尋網頁
      if search_url:
        webbrowser.open(search_url)

      self.send_response(200)
      self.send_header('Access-Control-Allow-Origin', '*')
      self.send_header('Content-Type', 'application/json')
      self.end_headers()
      self.wfile.write(json.dumps({'status': 'ok'}).encode('utf-8'))


if __name__ == '__main__':
  server_address = ('127.0.0.1', 5000)
  httpd = HTTPServer(server_address, RequestHandler)
  print('Python 橋接伺服器已啟動於 http://127.0.0.1:5000 ...')
  httpd.serve_forever()