import re
import shutil
import subprocess

from modules.log_bridge import log_error, log_info, log_warn


_VALID_AGGRESSION = {1, 3, 4}
_VALID_FORMATS = {"normal", "brief", "verbose", "json", "xml"}
_VALID_REDIRECT = {"never", "http-only", "same-site", "always"}
# Permissive sanity check: must contain at least one URL-ish/host-ish char run.
_TARGET_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/\-?&=%+#@\[\]~]*$")


def handle_whatweb(args: dict) -> str:
    target = (args.get("target") or "").strip()
    input_file = (args.get("input_file") or "").strip()
    aggression = args.get("aggression", 1)
    output_format = args.get("output_format", "normal")

    user_agent = args.get("user_agent")
    header = args.get("header")
    proxy = args.get("proxy")
    proxy_user = args.get("proxy_user")
    cookie = args.get("cookie")
    user = args.get("user")
    follow_redirect = args.get("follow_redirect")
    max_redirects = args.get("max_redirects")
    plugins = args.get("plugins")
    grep = args.get("grep")
    max_threads = args.get("max_threads")
    open_timeout = args.get("open_timeout")
    read_timeout = args.get("read_timeout")
    wait = args.get("wait")
    verbose = bool(args.get("verbose", False))
    quiet = bool(args.get("quiet", False))
    no_errors = bool(args.get("no_errors", False))

    if not target and not input_file:
        return "Error: 'target' or 'input_file' parameter is required"

    if target and not _TARGET_RE.match(target):
        return f"Error: target {target!r} contains unsupported characters"

    try:
        aggression = int(aggression)
    except (TypeError, ValueError):
        return f"Error: aggression must be an integer, got {aggression!r}"
    if aggression not in _VALID_AGGRESSION:
        return f"Error: aggression must be one of {sorted(_VALID_AGGRESSION)} (whatweb skips 2)"

    if output_format not in _VALID_FORMATS:
        return f"Error: output_format must be one of {sorted(_VALID_FORMATS)}"

    if follow_redirect is not None and follow_redirect not in _VALID_REDIRECT:
        return f"Error: follow_redirect must be one of {sorted(_VALID_REDIRECT)}"

    for _name, _val in (
        ("max_redirects", max_redirects),
        ("max_threads", max_threads),
        ("open_timeout", open_timeout),
        ("read_timeout", read_timeout),
        ("wait", wait),
    ):
        if _val is not None:
            try:
                int(_val)
            except (TypeError, ValueError):
                return f"Error: {_name} must be an integer, got {_val!r}"

    try:
        sub_timeout = int(args.get("timeout", 120))
    except (TypeError, ValueError):
        return f"Error: timeout must be an integer, got {args.get('timeout')!r}"

    if shutil.which("whatweb") is None:
        return "Error: whatweb not found. Install with: sudo apt install -y whatweb"

    cmd = ["whatweb", "-a", str(aggression)]

    if output_format == "normal":
        cmd.append("--color=never")
    elif output_format == "brief":
        cmd.append("--log-brief=/dev/stdout")
        cmd.append("--color=never")
    elif output_format == "verbose":
        cmd.append("--log-verbose=/dev/stdout")
        cmd.append("--color=never")
    elif output_format == "json":
        cmd.append("--log-json=/dev/stdout")
    elif output_format == "xml":
        cmd.append("--log-xml=/dev/stdout")

    if user_agent:
        cmd.extend(["-U", str(user_agent)])
    if header:
        for line in str(header).splitlines():
            line = line.strip()
            if line:
                cmd.extend(["-H", line])
    if proxy:
        cmd.extend(["--proxy", str(proxy)])
    if proxy_user:
        cmd.extend(["--proxy-user", str(proxy_user)])
    if cookie:
        cmd.extend(["-c", str(cookie)])
    if user:
        cmd.extend(["-u", str(user)])
    if follow_redirect:
        cmd.extend(["--follow-redirect", str(follow_redirect)])
    if max_redirects is not None:
        cmd.extend(["--max-redirects", str(int(max_redirects))])
    if plugins:
        cmd.extend(["-p", str(plugins)])
    if grep:
        cmd.extend(["-g", str(grep)])
    if max_threads is not None:
        cmd.extend(["-t", str(int(max_threads))])
    if open_timeout is not None:
        cmd.extend(["--open-timeout", str(int(open_timeout))])
    if read_timeout is not None:
        cmd.extend(["--read-timeout", str(int(read_timeout))])
    if wait is not None:
        cmd.extend(["--wait", str(int(wait))])
    if verbose:
        cmd.append("-v")
    if quiet:
        cmd.append("-q")
    if no_errors:
        cmd.append("--no-errors")

    if input_file:
        cmd.extend(["-i", input_file])
    if target:
        cmd.append(target)

    log_info(
        f"whatweb scan starting target={target or input_file!r} "
        f"aggression={aggression} format={output_format}"
    )

    try:
        result = subprocess.run(
            cmd,
            shell=False,
            capture_output=True,
            text=True,
            timeout=sub_timeout,
        )
    except subprocess.TimeoutExpired:
        log_warn("whatweb scan timed out", extra={"target": target, "timeout": sub_timeout})
        return f"Error: whatweb scan timed out after {sub_timeout}s."
    except FileNotFoundError:
        return "Error: whatweb not found. Install with: sudo apt install -y whatweb"
    except Exception as e:
        log_error("whatweb handler failed", exception=e, extra={"target": target})
        return f"Error running whatweb: {e}"

    stdout = (result.stdout or "").strip()
    stderr = (result.stderr or "").strip()

    if result.returncode != 0 and not stdout:
        msg = stderr or f"whatweb exited with code {result.returncode}"
        log_warn("whatweb non-zero exit", extra={"returncode": result.returncode, "stderr": stderr[:500]})
        return f"Error: {msg}"

    if not stdout:
        return "No technology information detected."

    if len(stdout) > 4000:
        marker = "\n... [truncated, output exceeded 4000 chars]"
        return stdout[: 4000 - len(marker)] + marker
    return stdout
