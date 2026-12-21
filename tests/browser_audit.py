"""Optional real-browser regression checks through an enabled Orca browser.

Run after building and serving preview/: python3 tests/browser_audit.py --page PAGE_ID
No browser dependencies are installed; Orca owns the browser session.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

PATHS = ['/', '/articles/', '/topics/', '/topics/automation-api/',
         '/articles/test-automation-priorities/', '/about/', '/editorial-policy/', '/404.html']

METRICS = r'''(() => {
  const rect = element => element.getBoundingClientRect();
  const width = innerWidth;
  const main = document.querySelector('main');
  const targets = [...document.querySelectorAll('.header-inner nav a,.toc a,.footer-inner nav a,.topic-strip-inner a,.topic-card h3 a,.text-link,.breadcrumbs a')];
  const coreText = document.querySelector('.yolk-core strong');
  const overlap = coreText ? [...document.querySelectorAll('.figure-label')].filter(element => {
    const a = rect(element), b = rect(coreText);
    return Math.min(a.right,b.right) > Math.max(a.left,b.left) + 1 &&
           Math.min(a.bottom,b.bottom) > Math.max(a.top,b.top) + 1;
  }).map(element => element.textContent.trim()) : [];
  return {
    width,
    documentWidth: document.documentElement.scrollWidth,
    smallTargets: width <= 760 ? targets.filter(element => {
      const r = rect(element); return r.height < 43.5 || r.width < 43.5;
    }).map(element => ({text:element.textContent.trim(),height:rect(element).height,width:rect(element).width})) : [],
    overlap,
    summaryBeforeToc: !document.querySelector('.toc') || Boolean(
      document.querySelector('.answer-box').compareDocumentPosition(document.querySelector('.toc')) & Node.DOCUMENT_POSITION_FOLLOWING),
    h1Count: document.querySelectorAll('h1').length,
    missingAnchors: [...document.querySelectorAll('a[href^="#"]')].filter(element =>
      element.hash && !document.getElementById(decodeURIComponent(element.hash.slice(1))))
      .map(element => element.hash),
    bodyFont: document.querySelector('.prose') ? parseFloat(getComputedStyle(document.querySelector('.prose')).fontSize) : null,
    focusTarget: main?.id
  };
})()'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--page', required=True, help='Orca browserPageId to use')
    parser.add_argument('--base-url', default='http://127.0.0.1:4175')
    parser.add_argument('--widths', default='320,390,768,1024,1440')
    parser.add_argument('--paths', default=','.join(PATHS))
    parser.add_argument('--output', help='Optional JSON evidence file')
    cli_name = 'orca-dev' if os.environ.get('ORCA_DEV_REPO_ROOT') else ('orca-ide' if sys.platform.startswith('linux') else 'orca')
    parser.add_argument('--orca', default=os.environ.get('ORCA_CLI_COMMAND') or shutil.which(cli_name))
    args = parser.parse_args()
    if not args.orca:
        parser.error('Orca CLI executable is required.')

    def cli(*command):
        result = subprocess.run([args.orca, *command, '--page', args.page, '--json'], capture_output=True, text=True)
        try:
            payload = json.loads(result.stdout)
        except ValueError as error:
            raise RuntimeError(result.stderr or result.stdout) from error
        if not payload.get('ok'):
            raise RuntimeError(payload.get('error', payload))
        return payload['result']

    def evaluate(expression):
        value = cli('eval', '--expression', expression)['result']
        return json.loads(value) if isinstance(value, str) else value

    results = []
    failures = []
    for width in map(int, args.widths.split(',')):
        for path in args.paths.split(','):
            cli('goto', '--url', args.base_url.rstrip('/') + path)
            # Orca resets emulation on navigation, so set it after every goto.
            viewport = ['viewport', '--width', str(width), '--height', '900', '--scale', '1']
            if width <= 760:
                viewport += ['--mobile']
            cli(*viewport)
            metrics = evaluate(METRICS)
            metrics['path'] = path
            errors = []
            if metrics['documentWidth'] > metrics['width'] + 1:
                errors.append('horizontal page overflow')
            if metrics['smallTargets']:
                errors.append('mobile navigation targets smaller than 44px')
            if metrics['overlap']:
                errors.append('diagram label covers core text')
            if not metrics['summaryBeforeToc']:
                errors.append('core answer appears after the table of contents')
            if metrics['h1Count'] != 1 or metrics['missingAnchors']:
                errors.append('heading or anchor structure')
            if metrics['bodyFont'] and metrics['bodyFont'] < 17:
                errors.append('article text too small')
            if path == '/articles/test-automation-priorities/':
                cli('focus', '--selector', '.skip-link')
                cli('keypress', '--key', 'Enter')
                focus = evaluate('({id:document.activeElement.id,outline:getComputedStyle(document.activeElement).outlineStyle})')
                metrics['skipFocus'] = focus
                if focus['id'] != 'main':
                    errors.append('skip link does not move keyboard focus')
            metrics['errors'] = errors
            results.append(metrics)
            if errors:
                failures.append('%s @ %d: %s' % (path, width, '; '.join(errors)))
        print('Checked width %dpx' % width, flush=True)
    report = {'cases': len(results), 'failures': failures, 'results': results}
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'cases': len(results), 'failures': failures}, ensure_ascii=False, indent=2))
    return bool(failures)


if __name__ == '__main__':
    sys.exit(main())
