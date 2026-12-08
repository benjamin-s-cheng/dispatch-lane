import os
import subprocess
import sys
import time
from urllib.request import urlopen

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SERVICES = [
    ("lane.services.classifier", "8201"),
    ("lane.services.policy", "8202"),
    ("lane.services.responder", "8203"),
    ("lane.services.worker", None),
    ("lane.services.gateway", "8200"),
]


def wait_health(port, timeout=15):
    deadline = time.time() + timeout
    url = "http://127.0.0.1:%s/health" % port
    while time.time() < deadline:
        try:
            with urlopen(url, timeout=1) as res:
                if res.status == 200:
                    return
        except Exception:
            time.sleep(0.15)
    raise RuntimeError("timed out waiting for %s" % url)


def main():
    procs = []
    try:
        for module, port in SERVICES:
            env = dict(os.environ)
            if port:
                env["PORT"] = port
            procs.append(subprocess.Popen([sys.executable, "-m", module], cwd=ROOT, env=env))
        for _module, port in SERVICES:
            if port:
                wait_health(port)
        print("gateway http://127.0.0.1:8200/message")
        while True:
            time.sleep(0.5)
            for proc in procs:
                if proc.poll() is not None:
                    raise RuntimeError("a service exited")
    except KeyboardInterrupt:
        pass
    finally:
        for proc in procs:
            if proc.poll() is None:
                proc.terminate()


if __name__ == "__main__":
    main()
