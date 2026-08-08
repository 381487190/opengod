# -*- coding: utf-8 -*-
"""OpenGod 引擎 — SSH 隧道工具（带自动重连）

本机 127.0.0.1:18899 -> SSH -> 服务器 64.90.12.213:8899（agnes 代理）
绕开 OmniRoute 容器与 nginx，直连稳定代理层。
特性：SSH keepalive（30s）+ transport 断线自动重连（5s 后），长稳运行。
用法: python tunnel.py （保持前台运行；后台请用 run_in_background）
"""
import select
import socket
import threading
import time

import paramiko

HOST = "64.90.12.213"
SSH_PORT = 22
USER = "root"
PWD = "19950721minG"
LOCAL_PORT = 18899
REMOTE_HOST = "127.0.0.1"
REMOTE_PORT = 8899
KEEPALIVE = 30
RECONNECT_DELAY = 5


def forward(local_sock, chan):
    try:
        while True:
            r, w, x = select.select([local_sock, chan], [], [], 1)
            if local_sock in r:
                data = local_sock.recv(8192)
                if not data:
                    break
                chan.sendall(data)
            if chan in r:
                data = chan.recv(8192)
                if not data:
                    break
                local_sock.sendall(data)
    except Exception:
        pass
    finally:
        for s in (local_sock, chan):
            try:
                s.close()
            except Exception:
                pass


def run_tunnel():
    ssh = None
    server = None
    while True:
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(HOST, SSH_PORT, USER, PWD, timeout=30)
            transport = ssh.get_transport()
            transport.set_keepalive(KEEPALIVE)
            print("ssh connected", flush=True)

            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(("127.0.0.1", LOCAL_PORT))
            server.listen(100)
            print("tunnel up: 127.0.0.1:%d -> %s:%d"
                  % (LOCAL_PORT, REMOTE_HOST, REMOTE_PORT), flush=True)

            while True:
                if not transport.is_active():
                    raise RuntimeError("transport dead")
                r, _, _ = select.select([server], [], [], 1)
                if not r:
                    continue
                sock, _ = server.accept()
                try:
                    chan = transport.open_channel(
                        "direct-tcpip", (REMOTE_HOST, REMOTE_PORT),
                        sock.getpeername())
                except Exception:
                    sock.close()
                    continue
                threading.Thread(target=forward, args=(sock, chan),
                                 daemon=True).start()
        except KeyboardInterrupt:
            break
        except Exception as e:
            print("tunnel error: %s — reconnecting in %ds"
                  % (e, RECONNECT_DELAY), flush=True)
        finally:
            try:
                if server is not None:
                    server.close()
            except Exception:
                pass
            try:
                if ssh is not None:
                    ssh.close()
            except Exception:
                pass
            server = None
            ssh = None
        time.sleep(RECONNECT_DELAY)


if __name__ == "__main__":
    run_tunnel()
