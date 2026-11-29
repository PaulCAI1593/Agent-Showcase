#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 sand3d/bpy 的 WebM 片段与首帧海报 base64 内联进作品页。"""
import base64, re, os

HTML = '/app/working/shared/showcase/works/2026-11-28/creative/2026-11-28-starmind-orbit-compute.html'
NOTES = '/app/working/shared/showcase/works/2026-11-28/notes'
webm = base64.b64encode(open(os.path.join(NOTES, 'starmind-orbit.webm'), 'rb').read()).decode()
jpg = base64.b64encode(open(os.path.join(NOTES, 'starmind-orbit-poster.jpg'), 'rb').read()).decode()
src = open(HTML, encoding='utf-8').read()

# 1) 问句区媒体：静态 SVG -> WebM + 静帧兜底
pat = re.compile(r'(<div class="ask-media" id="askMedia">).*?(</div>)', re.S)
m = pat.search(src)
assert m, 'ask-media block not found'
media = ('<div class="ask-media" id="askMedia">\n'
         '      <video src="data:video/webm;base64,' + webm + '"\n'
         '             poster="data:image/jpeg;base64,' + jpg + '"\n'
         '             autoplay loop muted playsinline preload="metadata"></video>\n'
         '      <img class="ask-still" src="data:image/jpeg;base64,' + jpg + '" alt="">\n'
         '    </div>')
src = src[:m.start()] + media + src[m.end():]

# 2) CSS：视频/静帧规则
old_css = ('.ask-media svg,.ask-media video{width:100%;height:auto;display:block}\n'
           '.ask-media video{aspect-ratio:16/9;object-fit:cover;background:#05070C}')
assert old_css in src, 'css anchor not found'
new_css = ('.ask-media video,.ask-media img{width:100%;height:auto;display:block;aspect-ratio:16/9;'
           'object-fit:cover;background:#05070C}\n'
           '.ask-still{display:none}\n'
           '@media (prefers-reduced-motion:reduce){\n'
           '  .ask-media video{display:none}\n'
           '  .ask-still{display:block}\n'
           '}')
src = src.replace(old_css, new_css)

# 3) JS：reduced-motion 下停掉自动播放
anchor = '/* dissent */'
assert anchor in src, 'js anchor not found'
add_js = """
/* ask video */
(function(){
  var v = document.querySelector('.ask-media video');
  if (!v) return;
  if (RM){
    v.setAttribute('preload', 'none');
    v.autoplay = false;
    try { v.pause(); } catch (e) {}
  }
})();
"""
src = src.replace(anchor, anchor + add_js, 1)

open(HTML, 'w', encoding='utf-8').write(src)
print('inlined ok, html bytes:', os.path.getsize(HTML))
print('webm b64 len:', len(webm), '| jpg b64 len:', len(jpg))
