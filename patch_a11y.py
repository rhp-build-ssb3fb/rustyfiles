import sys
p = 'crates/rf-app/src/folder_view.rs'
s = open(p, encoding='utf8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
s = s.replace('\r\n', '\n')
LAB = '            let a11y_path = window.is_a11y_active().then(|| self.path_of(ei)).flatten().map(|p| SharedString::from(p.display().to_string()));\n'
def edit(anchor, idline, indent):
    global s
    assert s.count(anchor) == 1, anchor
    new = LAB + anchor.replace(idline + '\n', idline + '\n' + indent + '.role(Role::ListBoxOption)\n' + indent + '.when_some(a11y_path, |d, label| d.aria_label(label))\n')
    s = s.replace(anchor, new)
edit('            let row = h_flex()\n                .id(("row", vi))\n', '                .id(("row", vi))', '                ')
edit('        let cell = base\n            .id(("cell", vi))\n', '            .id(("cell", vi))', '            ')
edit('            out.push(\n                h_flex()\n                    .id(("crow", vi))\n', '                    .id(("crow", vi))', '                    ')
open(p, 'w', encoding='utf8', newline='').write(s.replace('\n', nl))
print('patched')
