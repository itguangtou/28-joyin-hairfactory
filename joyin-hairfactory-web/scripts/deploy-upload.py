import os
import sys

import paramiko

HOST = "203.160.55.52"
USER = "root"
PASSWORD = os.environ.get("DEPLOY_PASSWORD", "")
LOCAL_DIST = os.path.join(os.path.dirname(__file__), "..", "dist")
REMOTE_BASE = "/www/wwwroot/joyin-hairfactory/joyin-hairfactory-web"


def ensure_remote_dir(sftp, path: str) -> None:
    parts = path.strip("/").split("/")
    current = ""
    for part in parts:
        current += "/" + part
        try:
            sftp.stat(current)
        except FileNotFoundError:
            sftp.mkdir(current)


def upload_dir(sftp, local_dir: str, remote_dir: str) -> None:
    ensure_remote_dir(sftp, remote_dir)
    for root, _, files in os.walk(local_dir):
        rel = os.path.relpath(root, local_dir)
        remote_root = remote_dir if rel == "." else remote_dir.rstrip("/") + "/" + rel.replace("\\", "/")
        ensure_remote_dir(sftp, remote_root)
        for name in files:
            local_path = os.path.join(root, name)
            remote_path = remote_root.rstrip("/") + "/" + name
            sftp.put(local_path, remote_path)
            print(f"uploaded: {remote_path}")


def main() -> int:
    if not PASSWORD:
        print("DEPLOY_PASSWORD env var is required", file=sys.stderr)
        return 1

    local_dist = os.path.abspath(LOCAL_DIST)
    if not os.path.isdir(local_dist):
        print(f"dist folder not found: {local_dist}", file=sys.stderr)
        return 1

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, username=USER, password=PASSWORD, timeout=30)
    sftp = client.open_sftp()

    stdin, stdout, stderr = client.exec_command(
        f"mkdir -p {REMOTE_BASE}/assets && rm -f {REMOTE_BASE}/index.html {REMOTE_BASE}/favicon.ico {REMOTE_BASE}/favicon.png {REMOTE_BASE}/apple-touch-icon.png && rm -rf {REMOTE_BASE}/assets/*"
    )
    stdout.channel.recv_exit_status()
    err = stderr.read().decode().strip()
    if err:
        print("cleanup stderr:", err)

    upload_dir(sftp, local_dist, REMOTE_BASE)

    try:
        sftp.stat(REMOTE_BASE + "/index.html")
        print("verify ok: index.html on server")
    except FileNotFoundError:
        print("verify failed: index.html missing", file=sys.stderr)
        sftp.close()
        client.close()
        return 1

    stdin, stdout, stderr = client.exec_command(f"chown -R www:www {REMOTE_BASE}/index.html {REMOTE_BASE}/assets {REMOTE_BASE}/favicon.ico {REMOTE_BASE}/favicon.png {REMOTE_BASE}/apple-touch-icon.png 2>/dev/null; true")
    stdout.channel.recv_exit_status()

    sftp.close()
    client.close()
    print("deploy complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
