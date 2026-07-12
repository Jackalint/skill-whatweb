<div align="center">

# `whatweb`

### Whatweb

_Plugin-based web fingerprinting — identify CMS, frameworks, JS libs, servers, WAFs, analytics, devices_

[![MITRE ATT&CK](https://img.shields.io/static/v1?label=MITRE+ATT%26CK&message=Reconnaissance&color=e63946&style=for-the-badge)](https://attack.mitre.org/tactics/TA0043/) ![approval](https://img.shields.io/static/v1?label=approval&message=not+required&color=success&style=for-the-badge) ![root](https://img.shields.io/static/v1?label=root&message=never&color=success&style=for-the-badge)

</div>

---

## Overview

Identify technologies used by a website via 1800+ plugins. Detects CMS, JavaScript libraries, web servers, frameworks, analytics tools, WAFs, embedded devices, and account/email artifacts through HTTP fingerprinting.

## At a Glance

| Property | Value |
| :--- | :--- |
| **MITRE ATT&CK Tactic** | [Reconnaissance](https://attack.mitre.org/tactics/TA0043/) (`TA0043`) |
| **Requires Approval** | No |
| **Requires Root** | Never |
| **Install Timeout** | `180s` |

## Installation

<details open>
<summary><b>&nbsp;Install</b></summary>

```bash
sudo apt-get install -y git ruby ruby-dev && { [ -x /opt/WhatWeb/whatweb ] || { sudo rm -rf /opt/WhatWeb; sudo git clone --depth 1 https://github.com/urbanadventurer/WhatWeb.git /opt/WhatWeb; }; } && sudo ln -sf /opt/WhatWeb/whatweb /usr/local/bin/whatweb
```

</details>

<details>
<summary><b>&nbsp;Verify installation</b></summary>

```bash
command -v whatweb >/dev/null 2>&1 && whatweb --help >/dev/null 2>&1
```

</details>

<details>
<summary><b>&nbsp;Uninstall</b></summary>

```bash
sudo rm -f /usr/local/bin/whatweb; sudo rm -rf /opt/WhatWeb; sudo apt-get remove -y whatweb 2>/dev/null; true
```

</details>

> [!NOTE]
> Installing whatweb from upstream source (the Ubuntu apt package's require_relative paths are broken on 26.04). Clones /opt/WhatWeb and symlinks /usr/local/bin/whatweb.

## Documentation

| File | Contents |
| :--- | :--- |
| [`SKILL.md`](SKILL.md) | Parameter reference, returns, examples, edge cases |
| [`INSTALL.md`](INSTALL.md) | Install / uninstall pipeline |
| [`handler.py`](handler.py) | Python implementation |

---

<div align="center">

<sub>Part of the <b>OpenWar</b> <code>skills/tools</code> collection</sub>

</div>
