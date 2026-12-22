"""Validate English article translations: python3 scripts/check_translation.py [slug ...]"""

import json
import re
import sys

try:
    from .build import ROOT, BuildError, load_articles, load_translations, read_json
except ImportError:
    from build import ROOT, BuildError, load_articles, load_translations, read_json

HANGUL = re.compile('[가-힣]')


def main(slugs):
    content = ROOT / 'content'
    articles = load_articles(content, read_json(content / 'site.json'), False)
    names = slugs or sorted(p.name for p in (content / 'en/articles').iterdir())
    failures = 0
    for slug in names:
        try:
            translated = load_translations(content, articles, only={slug})
            if not translated:
                raise BuildError('번역이 없거나 원문이 발행되지 않았습니다.')
            a = translated[0]
            # Source titles may name Korean documents; everything else must be English.
            fields = json.dumps({k: a[k] for k in ('title', 'description', 'audience', 'question', 'summary', 'scope', 'topics')}, ensure_ascii=False)
            leftovers = HANGUL.findall(a['_body'] + fields + ''.join(s['supports'] for s in a['sources']))
            if leftovers:
                raise BuildError('한글이 남아 있습니다: %s' % ''.join(leftovers[:20]))
            print('OK', slug)
        except BuildError as error:
            failures += 1
            print('FAIL', slug, error)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
