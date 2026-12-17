# v2.1.2

ZTF 2.1.2 is a security fix for 2.1.1. The framework, `input.yml`
format, and state format are unchanged, so upgrade in place.

## What's Fixed

- **orjson is replaced with meteorjson.** `orjson` 3.10.6 through 3.13.0
  has unpatched vulnerabilities: serializing untrusted data can lead to
  code execution, and crafted JSON keys can be decoded as other keys
  through its key cache (CVE-2026-111182, CVE-2026-111186,
  CVE-2026-111189, CVE-2026-120505, CVE-2026-120506). There is no
  upstream fix. ZTF now depends on `meteorjson`, the API-compatible fork
  maintained by Trail of Bits, and no longer installs `orjson`. See the
  [Trail of Bits advisory](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/).
- **No real default password in generated examples.** The commented
  credentials hint in generated helper examples now shows
  `<username>:<password>`.

## Installation

Install from PyPI only:

```bash
pip install nutanix-ztf==2.1.2
uv pip install --prerelease=allow nutanix-ztf==2.1.2
```

## Upgrade notes

1. **Replace 2.1.1 pins with 2.1.2.**
2. **Remove orjson if nothing else needs it.** Upgrading does not
   uninstall `orjson` from an existing environment. If no other package
   requires it (`pip show orjson` lists no `Required-by`), run
   `pip uninstall orjson`.
3. **No configuration or state changes.**
