---
tool: whatweb
check: command -v whatweb >/dev/null 2>&1 && whatweb --help >/dev/null 2>&1
install: sudo apt-get install -y git ruby ruby-dev && { [ -x /opt/WhatWeb/whatweb ] || { sudo rm -rf /opt/WhatWeb; sudo git clone --depth 1 https://github.com/urbanadventurer/WhatWeb.git /opt/WhatWeb; }; } && sudo ln -sf /opt/WhatWeb/whatweb /usr/local/bin/whatweb
uninstall: sudo rm -f /usr/local/bin/whatweb; sudo rm -rf /opt/WhatWeb; sudo apt-get remove -y whatweb 2>/dev/null; true
startup_message: "Installing whatweb from upstream source (the Ubuntu apt package's require_relative paths are broken on 26.04). Clones /opt/WhatWeb and symlinks /usr/local/bin/whatweb."
timeout: 180
---
