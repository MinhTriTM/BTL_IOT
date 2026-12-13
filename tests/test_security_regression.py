"""Test hoi quy SEC-2026-12-14-383/384: khong secret ghi cung,
MQTT khong an danh, dashboard bat dang nhap truoc khi dieu khien relay.
Chay: python3 -m pytest tests/test_security_regression.py
hoac: python3 tests/test_security_regression.py [repo_root]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
EXTS = {'.py', '.ino', '.html', '.md', '.txt', '.conf', '.json', '.js', '.bat', '.ps1'}
PLACEHOLDER = ('CHANGE_ME', 'YOUR_', 'example', 'placeholder', '<', '${', 'os.environ')


def text_files():
    for p in ROOT.rglob('*'):
        if p.is_file() and '.git' not in p.parts and '.pio' not in p.parts \
                and 'tests' not in p.parts and p.suffix.lower() in EXTS:
            yield p


def test_no_hardcoded_secrets():
    bad = []
    pats = [r'BLYNK_AUTH_TOKEN\s+"([^"]+)"', r'BLYNK_TOKEN\s*=\s*"([^"]+)"',
            r'addAP\("[^"]*",\s*"([^"]*)"\)', r'autoConnect\("[^"]*",\s*"([^"]*)"\)',
            r'value="([^"]{20,})" id="(?:tg-token|cfg-blynk)"']
    for p in text_files():
        for i, line in enumerate(p.read_text(errors='ignore').splitlines(), 1):
            for pat in pats:
                m = re.search(pat, line)
                if m and not any(k in m.group(1) for k in PLACEHOLDER):
                    bad.append(f"{p.relative_to(ROOT)}:{i}")
    assert not bad, f"Secret ghi cung con o: {bad}"


def test_mosquitto_requires_auth():
    conf = (ROOT / 'ESP8266MCU_CH340/mosquitto.conf').read_text(errors='ignore')
    assert 'allow_anonymous false' in conf
    assert 'allow_anonymous true' not in conf
    assert 'password_file' in conf and 'acl_file' in conf


def test_dashboard_requires_login():
    html = (ROOT / 'ESP8266MCU_CH340/index.html').read_text(errors='ignore')
    assert 'signInWithEmailAndPassword' in html
    assert 'onAuthStateChanged' in html
    assert 'requireDashboardLogin' in html


def test_gitignore_blocks_secrets():
    gi = (ROOT / '.gitignore').read_text(errors='ignore')
    for needle in ('.env', 'secrets.h', '.pio/'):
        assert needle in gi, needle


if __name__ == '__main__':
    for name, fn in sorted({k: v for k, v in globals().items() if k.startswith('test_')}.items()):
        fn()
        print(f"PASS {name}")
    print("ALL PASS")
