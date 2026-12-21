const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const { test } = require('node:test');
const vm = require('node:vm');
const source = readFileSync(resolve(__dirname, '../assets/js/site.js'), 'utf8');

test('reading needs no clipboard or observer support', () => {
  vm.runInNewContext(source, {
    window: {}, navigator: {},
    document: { querySelectorAll: () => [] },
  });
});

test('visible heading updates the matching static TOC link', () => {
  const headings = [{ id: 'first' }, { id: 'second' }];
  const links = headings.map(heading => ({
    hash: `#${heading.id}`, attrs: {},
    setAttribute(key, value) { this.attrs[key] = value; },
    removeAttribute(key) { delete this.attrs[key]; },
  }));
  let notify;
  const observed = [];
  class Observer {
    constructor(callback) { notify = callback; }
    observe(target) { observed.push(target); }
  }
  vm.runInNewContext(source, {
    window: { IntersectionObserver: Observer }, IntersectionObserver: Observer, navigator: {},
    document: { querySelectorAll: () => links, getElementById: id => headings.find(h => h.id === id) },
  });
  assert.equal(observed.length, 2);
  notify([{ target: headings[1], isIntersecting: true }]);
  assert.equal(links[1].attrs['aria-current'], 'location');
  assert.equal(links[0].attrs['aria-current'], undefined);
});

test('code copy preserves code text and announces success or rejection', async () => {
  for (const rejected of [false, true]) {
    let listener, copied, status;
    const code = { textContent: 'const value = 1;\n' };
    const pre = {
      querySelector: () => code,
      append(button) { assert.equal(button.type, 'button'); },
      after(node) { status = node; },
    };
    vm.runInNewContext(source, {
      window: {}, navigator: { clipboard: { async writeText(value) {
        if (rejected) throw new Error('Permission denied');
        copied = value;
      } } },
      document: {
        querySelectorAll: selector => selector.startsWith('.toc') ? [] : [pre],
        createElement: () => ({ setAttribute() {}, addEventListener(type, callback) { listener = callback; } }),
      },
    });
    await listener();
    if (rejected) assert.match(status.textContent, /직접 선택/);
    else {
      assert.equal(copied, code.textContent);
      assert.match(status.textContent, /복사했습니다/);
    }
  }
});
