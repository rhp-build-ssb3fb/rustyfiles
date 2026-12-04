p = 'crates/rf-app/src/folder_view.rs'
s = open(p, encoding='utf8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
s = s.replace('\r\n', '\n')
anchor = '    fn item_hover(&mut self, vi: usize, on: bool, cx: &mut Context<Self>) {\n        self.menu_prefetch_hover(vi, on, cx);\n'
assert s.count(anchor) == 1
new = '''    /// Hover preview: a file held under the pointer for a moment is shown in DirectLook, as on Space; leaving it closes the preview again.
    fn look_on_hover(&self, vi: usize, on: bool) {
        static GEN: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);
        static OPEN: AtomicBool = AtomicBool::new(false);
        let generation = GEN.fetch_add(1, Ordering::SeqCst) + 1;
        if on {
            let Some(&ei) = self.visible.get(vi) else { return };
            if self.entries[ei as usize].is_dir() {
                return;
            }
            let Some(path) = self.path_of(ei) else { return };
            std::thread::spawn(move || {
                std::thread::sleep(Duration::from_millis(600));
                if GEN.load(Ordering::SeqCst) == generation {
                    OPEN.store(true, Ordering::SeqCst);
                    crate::look::ipc::send(crate::look::ipc::Msg::Show(path, crate::look::ShowOpts::default()), true);
                }
            });
        } else if OPEN.load(Ordering::SeqCst) {
            std::thread::spawn(move || {
                std::thread::sleep(Duration::from_millis(400));
                if GEN.load(Ordering::SeqCst) == generation && OPEN.swap(false, Ordering::SeqCst) {
                    crate::look::ipc::send(crate::look::ipc::Msg::Close, false);
                }
            });
        }
    }

''' + anchor + '        self.look_on_hover(vi, on);\n'
s = s.replace(anchor, new)
open(p, 'w', encoding='utf8', newline='').write(s.replace('\n', nl))
print('patched')
