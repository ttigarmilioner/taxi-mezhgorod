// Мини-рантайм макетов: рисует шаблон <x-dc> через React и подставляет {{значения}} из renderVals().
(() => {
  const CDN = 'https://cdn.jsdelivr.net/npm/';
  const load = (src) => new Promise((ok, fail) => {
    const s = document.createElement('script');
    s.src = CDN + src; s.onload = ok; s.onerror = fail; document.head.append(s);
  });
  const hide = document.createElement('style');
  hide.textContent = 'x-dc{display:none}';
  document.head.append(hide);

  const NAMES = { class: 'className', for: 'htmlFor', onclick: 'onClick', onchange: 'onChange', onsubmit: 'onSubmit',
    novalidate: 'noValidate', autocomplete: 'autoComplete' };
  const camel = (s) => s.replace(/-(\w)/g, (_, c) => c.toUpperCase());
  const get = (path, vals) => path === 'true' ? true : path === 'false' ? false
    : path.split('.').reduce((o, k) => (o == null ? o : o[k]), vals);
  const fill = (text, vals) => {
    const whole = text.match(/^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/);
    if (whole) return get(whole[1], vals);
    return text.replace(/\{\{\s*([^}]+?)\s*\}\}/g, (_, p) => get(p, vals) ?? '');
  };
  const styleObj = (css) => Object.fromEntries(css.split(';').filter((r) => r.includes(':')).map((r) => {
    const i = r.indexOf(':');
    return [camel(r.slice(0, i).trim()), r.slice(i + 1).trim()];
  }));
  const draw = (node, vals, key) => {
    if (node.nodeType === 3) return node.data.includes('{{') ? node.data.replace(/\{\{\s*([^}]+?)\s*\}\}/g, (_, p) => get(p, vals) ?? '') : node.data;
    if (node.nodeType !== 1) return null;
    const kids = () => [...node.childNodes].map((n, i) => draw(n, vals, i));
    if (node.localName === 'helmet') return null;
    if (node.localName === 'sc-if') return fill(node.getAttribute('value'), vals) ? React.createElement(React.Fragment, { key }, ...kids()) : null;
    const props = { key };
    for (const { name, value } of node.attributes) {
      const v = fill(value, vals);
      if (name === 'style') props.style = styleObj(String(v));
      else props[NAMES[name] || (/^(aria|data)-/.test(name) ? name : camel(name))] = v;
    }
    return React.createElement(node.localName === 'svg' || node.namespaceURI.endsWith('svg') ? node.tagName : node.localName, props, ...kids());
  };

  const ready = new Promise((ok) => document.addEventListener('DOMContentLoaded', ok));
  (async () => {
    await load('react@18.3.1/umd/react.production.min.js');
    await load('react-dom@18.3.1/umd/react-dom.production.min.js');
    await ready;
    const tpl = document.querySelector('x-dc');
    document.head.append(...tpl.querySelectorAll('helmet > *'));
    class DCLogic extends React.Component {
      render() { const vals = this.renderVals(); return [...tpl.childNodes].map((n, i) => draw(n, vals, i)); }
    }
    const code = document.querySelector('[data-dc-script]').textContent;
    const Component = new Function('DCLogic', code + '\nreturn Component;')(DCLogic);
    const root = document.createElement('div');
    document.body.prepend(root);
    ReactDOM.createRoot(root).render(React.createElement(Component));
  })();
})();
