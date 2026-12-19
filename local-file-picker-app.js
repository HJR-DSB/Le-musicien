'use strict';

// 用浏览器显示本地页面：只监听回环地址，不向局域网开放。
const http = require('http');
const net = require('net');
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');

const host = '127.0.0.1';
const preferredPort = 8765;
const pagePath = path.join(__dirname, 'webui-file-picker-demo.html');

function openBrowser(url) {
  if (process.env.NO_BROWSER === '1') return;
  // cmd.exe 不按 C 运行库的规则解析命令行：参数若交给 Node 自动加引号，
  // 引号会被转义成 \"，start 收到的就是一个坏路径，浏览器打不开。
  // 这里原样传递参数，让命令行恰好是 start "" "http://127.0.0.1:端口/"。
  execFile(
    process.env.ComSpec || 'cmd.exe',
    ['/d', '/s', '/c', `start "" "${url}"`],
    { windowsVerbatimArguments: true },
    () => {},
  );
}

const server = http.createServer((request, response) => {
  if (request.url !== '/' && request.url !== '/index.html') {
    response.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    response.end('Not found');
    return;
  }

  fs.readFile(pagePath, (error, content) => {
    if (error) {
      response.writeHead(500, { 'Content-Type': 'text/plain; charset=utf-8' });
      response.end('无法读取网页文件');
      return;
    }
    response.writeHead(200, {
      'Content-Type': 'text/html; charset=utf-8',
      'Content-Length': content.length,
      'Cache-Control': 'no-store',
    });
    if (request.method === 'HEAD') response.end();
    else response.end(content);
  });
});

function start(port, allowFallback) {
  server.once('error', (error) => {
    if (allowFallback && error.code === 'EADDRINUSE') start(0, false);
    else throw error;
  });

  server.listen(port, host, () => {
    const actualPort = server.address().port;
    const url = `http://${host}:${actualPort}/`;
    console.log('本地网页应用已启动');
    console.log(`访问地址：${url}`);
    console.log('按 Ctrl+C 可停止服务。');
    openBrowser(url);
  });
}

// Windows 上 SO_REUSEADDR 允许两个进程绑定同一个端口，光靠 listen 的
// EADDRINUSE 判断不出端口已被占用，所以先探一下有没有人在监听。
function isPortInUse(port, callback) {
  const probe = net.connect({ host, port });
  let settled = false;
  const finish = (inUse) => {
    if (settled) return;
    settled = true;
    probe.destroy();
    callback(inUse);
  };
  probe.setTimeout(300);
  probe.once('connect', () => finish(true));
  probe.once('timeout', () => finish(false));
  probe.once('error', () => finish(false));
}

isPortInUse(preferredPort, (inUse) => start(inUse ? 0 : preferredPort, true));
