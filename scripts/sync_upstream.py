#!/usr/bin/env python3
"""Strict QX-to-Surge converter. Fetch/validate everything before writing outputs."""
import argparse
import hashlib
import json
import re
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
# Support sibling helpers when the converter is loaded by offline test tools.
import sys
if str(ROOT / 'scripts') not in sys.path:
    sys.path.insert(0, str(ROOT / 'scripts'))
RAW = 'https://raw.githubusercontent.com/RoaycL/Surge/main/'
SOURCES = {
    'Pinduoduo': 'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/Pinduoduo.snippet',
    'hlwxx_remove_ads': 'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/hlwxx_remove_ads.snippet',
    'Weibo': 'https://raw.githubusercontent.com/fmz200/wool_scripts/main/QuantumultX/rewrite/split/partW/WeiBo.snippet',
    'TxvideoAD': 'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/TxvideoAD.snippet',
}
WEIBO_MISSING_SCRIPT = 'https://raw.githubusercontent.com/Keywos/rule/master/script/weibo_us/js/index.js'
SCRIPT_ALLOWLIST = {
    'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/hlwxx_remove_ads.js',
    'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/hlwxx_remove_ads.js?v=2.1.0',
    WEIBO_MISSING_SCRIPT,
    'https://raw.githubusercontent.com/fmz200/wool_scripts/main/Scripts/template/req_replace_body.js',
    'https://raw.githubusercontent.com/fmz200/wool_scripts/main/Scripts/weibo/weibo_ads.js',
    'https://raw.githubusercontent.com/fmz200/wool_scripts/main/Scripts/weibo/weibo_lite.js',
    'https://raw.githubusercontent.com/fmz200/wool_scripts/main/Scripts/weibo/weibo_main.js',
    'https://raw.githubusercontent.com/zmqcherish/proxy-script/main/weibo_launch.js',
    'https://raw.githubusercontent.com/zmqcherish/proxy-script/main/weibo_main.js',
    'https://github.com/fmz200/wool_scripts/raw/main/Scripts/weibo/weibo_vip.js',
}
PDD_SCRIPT = 'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/Pinduoduo.js'
TX_SCRIPT = 'https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/Txvideoad.js'
ECHO_DICT = 'https://raw.githubusercontent.com/fmz200/wool_scripts/main/Scripts/template/reject-dict.json'


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


class Fetcher:
    def __init__(self, offline=False):
        self.offline = offline
        self.cache = ROOT / 'work-cache'
        self.cache.mkdir(exist_ok=True)
        self.manifest = {}

    def get(self, url):
        path = self.cache / (hashlib.sha256(url.encode()).hexdigest() + '.txt')
        if self.offline:
            text = path.read_text()
        else:
            for attempt in range(3):
                try:
                    request = Request(url, headers={'User-Agent': 'RoaycL-Surge-Upstream-Sync'})
                    with urlopen(request, timeout=30) as response:
                        data = response.read(2_000_001)
                    if len(data) > 2_000_000:
                        raise ValueError('Upstream file exceeds 2 MB: ' + url)
                    text = data.decode('utf-8-sig')
                    if not text.strip():
                        raise ValueError('Empty upstream file: ' + url)
                    path.write_text(text)
                    break
                except Exception:
                    if attempt == 2:
                        raise
                    time.sleep(1 + attempt)
        self.manifest[url] = sha(text)
        return text


def jq_plan(expression):
    """Compile only the supported jq subset; never silently ignore a new filter."""
    if not (expression.startswith("'") and expression.endswith("'")):
        raise ValueError('Expected a quoted jq filter')
    expression = expression[1:-1].strip()
    match = re.fullmatch(r'del\(([^()]+)\)(.*)', expression)
    if not match:
        raise ValueError('Unsupported jq filter: ' + expression)
    paths = [p.strip() for p in match[1].split(',')]
    if not all(re.fullmatch(r'\.[A-Za-z_][\w]*(?:\.[A-Za-z_][\w]*)*', p) for p in paths):
        raise ValueError('Unsupported jq path: ' + expression)
    tail = match[2].strip()
    expected = '| if .result.bottom_tabs then .result.bottom_tabs |= map(select(.link == "index.html" or .link == "chat_list.html" or .link == "personal.html")) else . end'
    if tail and tail != expected:
        raise ValueError('Unsupported jq operation: ' + tail)
    return {'delete': [p[1:].split('.') for p in paths], 'tabs': bool(tail)}


def jq_expression(argument):
    if not argument or not (argument.startswith("'") and argument.endswith("'")):
        raise ValueError('Expected a quoted jq filter')
    expression = argument[1:-1]
    if not expression.strip() or any(c in expression for c in ("'", '\n', '\r')):
        raise ValueError('Unsupported jq quoting')
    return expression


def parse_qx(text):
    rules, routes, hosts, metadata = [], [], [], []
    updated = ''
    for num, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith('//'):
            continue
        if line.startswith('#!'):
            if re.match(r'#!(?:name|desc|author|icon|homepage|date)\s*=', line):
                metadata.append(line)
            elif re.match(r'#!update\s*=', line):
                updated = line.split('=', 1)[1].strip()
            continue
        if line.startswith('#'):
            continue
        if line.startswith('hostname'):
            hosts.extend(h.strip() for h in line.split('=', 1)[1].split(',') if h.strip())
            continue
        match = re.fullmatch(r'(host|host-suffix|ip-cidr),\s*([^,]+),\s*reject', line, re.I)
        if match:
            kind = {'host': 'DOMAIN', 'host-suffix': 'DOMAIN-SUFFIX', 'ip-cidr': 'IP-CIDR'}[match[1].lower()]
            rules.append(f'{kind},{match[2].strip()},REJECT' + (',no-resolve' if kind == 'IP-CIDR' else ''))
            continue
        match = re.fullmatch(r'(\S+)\s+(?:(\S+)\s+url-and-header|url)\s+(\S+)(?:\s+(.*))?', line)
        if not match:
            raise ValueError(f'Unsupported QX syntax on line {num}: {line}')
        pattern, ua, action, arg = match.groups()
        # QX escapes slash as if in a JS literal; normalize for RegExp(string).
        pattern = pattern.replace(r'\/', '/')
        if ',' in pattern or '\n' in pattern:
            raise ValueError('Pattern needs Surge escaping review')
        route = {'pattern': pattern, 'ua': ua or '', 'action': action, 'arg': arg or ''}
        if action == 'jsonjq-response-body':
            jq_expression(arg)
            if ua:
                route['plan'] = jq_plan(arg)
        elif action in ('script-request-body', 'script-response-body'):
            if arg not in SCRIPT_ALLOWLIST and arg not in (TX_SCRIPT, PDD_SCRIPT):
                raise ValueError('New script dependency needs compatibility review: ' + str(arg))
        elif action == 'request-header':
            if arg != r'(\r\n)Accept-Encoding:.+(\r\n) request-header $1Accept-Encoding: identity$2':
                raise ValueError('Unsupported header rewrite: ' + str(arg))
        elif action == 'echo-response':
            if arg != 'text/html echo-response ' + ECHO_DICT:
                raise ValueError('Unsupported echo response: ' + str(arg))
        elif action not in ('reject', 'reject-dict'):
            raise ValueError('Unsupported QX action: ' + action)
        routes.append(route)
    if not routes or not hosts:
        raise ValueError('Upstream has no routes/hostname; review before publishing')
    metadata = [line for line in metadata if not line.startswith('#!category=')]
    # Keep the upstream revision date; QX snippets may spell it `#!update`.
    if updated and not any(re.match(r'#!date\s*=', line) for line in metadata):
        metadata.append('#!date=' + updated)
    if not any(re.match(r'#!desc\s*=\s*\S', line) for line in metadata):
        name = next((line.split('=', 1)[1].strip() for line in metadata if re.match(r'#!name\s*=', line)), '')
        metadata.append('#!desc=' + (name + '，' if name else '') + '由上游 Quantumult X 重写自动转换。')
    metadata.append('#!category=去广告')
    return metadata, rules, routes, list(dict.fromkeys(hosts))


RUNTIME = r'''
function applyPlan(body, plan) {
  const obj = JSON.parse(body);
  for (const path of plan.delete) {
    let node = obj;
    for (let i = 0; i < path.length - 1; i++) node = node == null ? null : node[path[i]];
    if (node !== null && typeof node === 'object') delete node[path[path.length - 1]];
  }
  if (plan.tabs && obj.result && obj.result.bottom_tabs) {
    if (!Array.isArray(obj.result.bottom_tabs)) throw new Error('bottom_tabs is not an array');
    obj.result.bottom_tabs = obj.result.bottom_tabs.filter(x => x && ['index.html', 'chat_list.html', 'personal.html'].includes(x.link));
  }
  return JSON.stringify(obj);
}
const responsePhase = typeof $response !== 'undefined' && $response !== null;
const headers = $request.headers || {};
const uaKey = Object.keys(headers).find(k => k.toLowerCase() === 'user-agent');
const userAgent = headers[uaKey] || '';
let finished = false;
function finish(value) { if (!finished) { finished = true; $done(value || {}); } }
try {
  let newHeaders;
  for (const route of routes) {
    const isResponse = route.action === 'jsonjq-response-body' || route.action === 'script-response-body';
    if (responsePhase !== isResponse) continue;
    if (!new RegExp(route.pattern).test($request.url) || (route.ua && !new RegExp(route.ua).test(userAgent))) continue;
    if (route.action === 'request-header') {
      newHeaders = Object.assign({}, headers);
      for (const key of Object.keys(newHeaders)) if (key.toLowerCase() === 'accept-encoding') delete newHeaders[key];
      newHeaders['Accept-Encoding'] = 'identity';
      continue;
    }
    if (route.action === 'reject' || route.action === 'reject-dict' || route.action === 'echo-response') {
      const dict = route.action !== 'reject';
      finish({response: {status: dict ? 200 : 404, headers: {'Content-Type': route.action === 'echo-response' ? 'text/html' : dict ? 'application/json' : 'text/plain'}, body: dict ? '{}' : ''}});
    } else if (route.action === 'jsonjq-response-body') {
      finish({body: applyPlan($response.body, route.plan)});
    } else {
      handlers[route.handler]($request, responsePhase ? $response : undefined, finish);
    }
    return;
  }
  finish(newHeaders ? {headers: newHeaders} : {});
} catch (error) {
  console.log('upstream-adapter: ' + String(error));
  finish({});
}
})();
'''


def convert(name, text, fetch):
    if name == 'Pinduoduo':
        return convert_pdd(text, fetch)
    return convert_scripted(name, text, fetch)


def convert_scripted(name, text, fetch):
    metadata, rules, routes, hosts = parse_qx(text)
    # jq without a UA condition is expressed natively, never by the restricted JS
    # subset; a route left without a compiled plan would silently pass through.
    native_jq = [r for r in routes if r['action'] == 'jsonjq-response-body' and not r['ua']]
    routes = [r for r in routes if not (r['action'] == 'jsonjq-response-body' and not r['ua'])]
    if any(r['action'] == 'jsonjq-response-body' and 'plan' not in r for r in routes):
        raise ValueError('jq route without a compiled plan')
    handlers = []
    indexes = {}
    if any(route['action'] == 'echo-response' for route in routes):
        if json.loads(fetch.get(ECHO_DICT)) != {}:
            raise ValueError('Echo response template changed; review semantics')
    for route in routes:
        if route['action'].startswith('script-'):
            url = route['arg']
            if url not in indexes:
                source = fetch.get(url)
                # These vendored scripts support Surge natively. New QX-only APIs require review.
                if re.search(r'\$(?:request|response)\.bodyBytes', source):
                    raise ValueError('New binary script requires an explicit adapter: ' + url)
                indexes[url] = len(handlers)
                handlers.append('// Source: ' + url + '\nfunction($request, $response, $done) {\n' + source + '\n}')
            route['handler'] = indexes[url]
    bundle = '// Generated by scripts/sync_upstream.py; edit the converter, not this file.\n'
    bundle += '// Upstream: ' + SOURCES[name] + '\n(function() {\nconst handlers = [\n' + ',\n'.join(handlers) + '\n];\n'
    bundle += 'const routes = ' + json.dumps(routes, ensure_ascii=False) + ';\n' + RUNTIME
    module = '\n'.join(metadata) + '\n# Converted from: ' + SOURCES[name] + '\n# Generated automatically; upstream authors retain attribution.\n'
    if rules:
        module += '\n[Rule]\n' + '\n'.join(rules) + '\n'
    if native_jq:
        module += '\n[Body Rewrite]\n' + ''.join(f'http-response-jq {r["pattern"]} {r["arg"]}\n' for r in native_jq)
    if routes:
        module += '\n[Script]\n'
    for phase in ('request', 'response'):
        group = [r for r in routes if (r['action'] in ('script-response-body', 'jsonjq-response-body')) == (phase == 'response')]
        if not group:
            continue
        patterns = list(dict.fromkeys(r['pattern'] for r in group))
        pattern = '|'.join('(?:' + p + ')' for p in patterns)
        needs_body = phase == 'response' or any(r['action'] == 'script-request-body' for r in group)
        module += f'{name}-{phase} = type=http-{phase}, pattern={pattern}, requires-body={str(needs_body).lower()}, max-size=2097152, script-path={RAW}JS/{name}.surge.js, timeout=15\n'
    module += '\n[MITM]\nhostname = %APPEND% ' + ', '.join(hosts) + '\n'
    outputs = {f'Module/AdBlock/{name}.sgmodule': module}
    if routes:
        outputs[f'JS/{name}.surge.js'] = bundle
    return outputs


def convert_pdd(text, fetch=None):
    metadata, rules, routes, hosts = parse_qx(text)
    if any(r['action'].startswith('script-') for r in routes):
        # Only the reviewed text-response script is supported; do not silently
        # accept request scripts, UA conditions, or unrelated dependencies.
        if any(r['ua'] or r['action'] != 'script-response-body' or r['arg'] != PDD_SCRIPT for r in routes):
            raise ValueError('PDD gained UA/request/mixed script actions; review conversion')
        if fetch is None:
            raise ValueError('PDD script conversion requires a fetcher')
        return convert_scripted('Pinduoduo', text, fetch)
    if any(r['ua'] or r['action'] not in ('jsonjq-response-body', 'reject-dict') for r in routes):
        raise ValueError('PDD gained UA/script/new actions; review native conversion')
    module = '\n'.join(metadata) + '\n# Converted from: ' + SOURCES['Pinduoduo']
    module += '\n# Native jq: Surge iOS 5.14.0+ / Mac 5.9.0+.\n'
    module += '\n[Rule]\n' + '\n'.join(rules) + '\n'
    module += '\n[Body Rewrite]\n'
    for route in routes:
        if route['action'] == 'jsonjq-response-body':
            module += f'http-response-jq {route["pattern"]} {route["arg"]}\n'
    module += '\n[Map Local]\n'
    for route in routes:
        if route['action'] == 'reject-dict':
            module += route['pattern'] + ' data-type=text data="{}" status-code=200 header="Content-Type:application/json"\n'
    module += '\n[MITM]\nhostname = %APPEND% ' + ', '.join(hosts) + '\n'
    return {'Module/AdBlock/Pinduoduo.sgmodule': module}


def convert_tx(text, fetch):
    metadata, rules, routes, hosts = parse_qx(text)
    if len(routes) != 5 or any(r['arg'] != TX_SCRIPT for r in routes):
        raise ValueError('Tencent Video routing changed; review binary/text modes')
    source = fetch.get(TX_SCRIPT)
    if source.count('$request.bodyBytes') != 1 or source.count('$response.bodyBytes') != 1 or source.count('{ bodyBytes: toBuf(r) }') != 2:
        raise ValueError('Tencent Video script API changed; review adapter')
    source = source.replace('$request.bodyBytes', '$request.body').replace('$response.bodyBytes', '$response.body').replace('{ bodyBytes: toBuf(r) }', '{ body: r }')
    module = '\n'.join(metadata) + '\n# Converted from: ' + SOURCES['TxvideoAD'] + '\n\n[Rule]\n' + '\n'.join(rules) + '\n\n[Script]\n'
    for i, route in enumerate(routes):
        phase = 'request' if route['action'] == 'script-request-body' else 'response'
        binary = 'rdelivery' not in route['pattern']
        module += f'TxvideoAD-{i} = type=http-{phase}, pattern={route["pattern"]}, requires-body=true, binary-body-mode={str(binary).lower()}, max-size=1048576, script-path={RAW}JS/Txvideoad.surge.js, timeout=10\n'
    module += '\n[MITM]\nhostname = %APPEND% ' + ', '.join(hosts) + '\n'
    return {'Module/AdBlock/TxvideoAD.sgmodule': module, 'JS/Txvideoad.surge.js': '// Original: TG@ZenMoFiShi; source: ' + TX_SCRIPT + '\n// Surge body API adaptation.\n' + source}


def convert_fanqie(text):
    from fanqie import convert_fanqie as convert
    return convert(text)


def validate(outputs):
    with tempfile.TemporaryDirectory() as temp:
        for path, content in outputs.items():
            if path.endswith('.js'):
                p = Path(temp) / Path(path).name
                p.write_text(content)
                subprocess.run(['node', '--check', str(p)], check=True, capture_output=True)
        # Validate URL regexes with JavaScript, which is also used by the dispatcher.
        patterns = []
        for path, content in outputs.items():
            if path.endswith('.sgmodule'):
                patterns.extend(re.findall(r'pattern=(.*?), requires-body=', content))
                for line in content.splitlines():
                    if line.startswith('http-response-jq '):
                        _, pattern, argument = line.split(' ', 2)
                        patterns.append(pattern)
                        expression = jq_expression(argument)
                        subprocess.run(['jq', '-n', 'if false then (' + expression + ') else empty end'], check=True, capture_output=True, timeout=5)
                    elif ' data-type=' in line:
                        patterns.append(line.split(' ', 1)[0])
        subprocess.run(['node', '-e', 'JSON.parse(require("fs").readFileSync(0,"utf8")).forEach(p=>new RegExp(p))'], input=json.dumps(patterns), text=True, check=True)


def retained_weibo():
    paths = ('upstreams/Weibo.snippet', 'Module/AdBlock/Weibo.sgmodule',
             'JS/Weibo.surge.js')
    files = {path: (ROOT / path).read_text() for path in paths}
    source = SOURCES['Weibo']
    _, _, routes, _ = parse_qx(files[paths[0]])
    deps = [source]
    if any(r['action'] == 'echo-response' for r in routes):
        deps.append(ECHO_DICT)
    deps.extend(dict.fromkeys(r['arg'] for r in routes if r['action'].startswith('script-')))
    previous = json.loads((ROOT / 'upstreams/lock.json').read_text())['sha256']
    if previous[source] != sha(files[paths[0]]):
        raise ValueError('Retained Weibo snippet does not match the previously published lockfile')
    return files, {url: previous[url] for url in deps}


def build_outputs(offline=False):
    fetch = Fetcher(offline)
    outputs = {}
    retained_hashes = {}
    for name, url in SOURCES.items():
        saved_manifest = fetch.manifest.copy()
        try:
            text = fetch.get(url)
            converted = convert_tx(text, fetch) if name == 'TxvideoAD' else convert(name, text, fetch)
        except HTTPError as error:
            if offline or name != 'Weibo' or error.code != 404 or error.url != WEIBO_MISSING_SCRIPT:
                raise
            retained, recorded = retained_weibo()
            for dep, digest in recorded.items():
                if dep in saved_manifest and saved_manifest[dep] != digest:
                    raise ValueError('A dependency shared with retained Weibo changed: ' + dep)
            retained_hashes.update(recorded)
            fetch.manifest = {**saved_manifest, **recorded}
            outputs.update(retained)
            print(f'::warning title=Weibo not refreshed::Upstream HTTP 404 at {error.url}; keeping last validated Weibo version.', flush=True)
        else:
            outputs['upstreams/' + name + '.snippet'] = text
            outputs.update(converted)
    if any(fetch.manifest.get(dep) != digest for dep, digest in retained_hashes.items()):
        raise ValueError('A dependency shared with retained Weibo changed')
    outputs['upstreams/lock.json'] = json.dumps({'sha256': fetch.manifest, 'static_sources': []}, indent=2, ensure_ascii=False) + '\n'
    return outputs, len(fetch.manifest)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--offline', action='store_true', help='Use an explicitly prefilled local cache; never fall back to it on network failure')
    args = parser.parse_args()
    outputs, sources_in_lock = build_outputs(args.offline)
    validate(outputs)
    changed = []
    for name, content in outputs.items():
        path = ROOT / name
        if not path.exists() or path.read_text() != content:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            changed.append(name)
    # A source that no longer needs a JS dispatcher (native jq/Map Local only)
    # must not leave a stale bundle published under the old URL.
    for name in SOURCES:
        rel = 'JS/' + ('Txvideoad' if name == 'TxvideoAD' else name) + '.surge.js'
        if (ROOT / rel).exists() and rel not in outputs:
            (ROOT / rel).unlink()
            changed.append(rel + ' (removed; native jq/Map Local)')
    print(json.dumps({'changed': changed, 'sources_in_lock': sources_in_lock}, ensure_ascii=False))


if __name__ == '__main__':
    main()
