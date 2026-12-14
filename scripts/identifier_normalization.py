"""Conservative, offline identifier syntax exercise; no identity resolution."""
import re
from urllib.parse import unquote, urlsplit

VERSION = "1"
DOI = re.compile(r"10\.\d{4,9}/[^\s?#]+", re.ASCII)
ARXIV = re.compile(r"(?:(?:\d{4}\.\d{4,5})|(?:[a-z][a-z.-]*/\d{7}))(?:v([1-9]\d*))?", re.ASCII | re.I)
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", re.ASCII)


def normalize(kind, raw):
    """Return evidence including distinct unknown, unrecognized and invalid states."""
    result = {"kind": kind, "raw": raw, "rule_version": VERSION,
              "status": "unrecognized", "canonical": None, "version": None}
    if isinstance(raw, str) and any(ord(c) < 32 or ord(c) == 127 for c in raw):
        result["status"] = "invalid"
        return result
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        result["status"] = "unknown"
        return result
    if not isinstance(raw, str):
        result["status"] = "invalid"
        return result
    if kind not in ("doi", "arxiv", "repository"):
        return result
    value = raw.strip()
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://", value):
        try:
            url = urlsplit(value)
            if (url.scheme.lower() != 'https' or url.username is not None or url.password is not None
                    or url.port not in (None, 443) or url.netloc.endswith(':')
                    or "?" in value or "#" in value):
                raise ValueError
            host = (url.hostname or '').lower()
            allowed = {'doi': {'doi.org', 'dx.doi.org'}, 'arxiv': {'arxiv.org'}, 'repository': {'github.com'}}
            if host not in allowed.get(kind, set()):
                raise ValueError
            if not url.path.startswith('/') or url.path.startswith('//'):
                raise ValueError
            value = url.path[1:]
            if kind in ('arxiv', 'repository') and re.search(r'%2f', value, re.I):
                raise ValueError
            if re.search(r'%(?![0-9a-fA-F]{2})', value):
                raise ValueError
            value = unquote(value, errors='strict')
            if kind == 'arxiv':
                if not value.startswith('abs/'):
                    raise ValueError
                value = value[4:]
        except (ValueError, UnicodeError):
            result['status'] = 'invalid'
            return result
    elif kind == 'doi' and value.lower().startswith('doi:'):
        value = value[4:].strip()
    elif kind == 'arxiv' and value.lower().startswith('arxiv:'):
        value = value[6:].strip()
    if re.search(r'%(?![0-9a-fA-F]{2})', value):
        result['status'] = 'invalid'
        return result
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        result['status'] = 'invalid'
        return result
    if kind == 'doi' and DOI.fullmatch(value) and value.isascii():
        canonical = value.lower()
    elif kind == 'arxiv' and (match := ARXIV.fullmatch(value)):
        canonical = value.lower()
        result['version'] = int(match.group(1)) if match.group(1) else None
        result['base'] = re.sub(r'v[1-9]\d*$', '', canonical)
    elif kind == 'repository' and REPO.fullmatch(value) and all(p not in ('.', '..') for p in value.split('/')):
        canonical = value.lower()
    else:
        result["status"] = "invalid"
        return result
    result.update(status='recognized', canonical=canonical)
    return result
