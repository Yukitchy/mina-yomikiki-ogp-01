# 5案のOGP HTML → ヘッドレスChromeで1200x630 PNG → 見比べボード index.html
import subprocess, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
LOGO = (R/'src/logo.png').as_uri()
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TITLE = 'よみきき | ポッドキャストの確認ツール'
DESC = '公開待ちの音源を聴いて、書き起こしを読んで、公開前に最終確認するポッドキャストの確認ツール。'
L1, L2 = '音源を聴いて、書き起こしを読んで', '公開前に最終確認するコックピット'
RED, INK = '#B12117', '#111111'
BASE = f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1200px;height:630px;overflow:hidden}}
body{{font-family:"Hiragino Kaku Gothic ProN","Hiragino Sans",sans-serif;color:{INK};-webkit-font-smoothing:antialiased;display:flex}}
.name{{font-weight:800;letter-spacing:.04em}}.sub{{font-weight:700;color:{RED};letter-spacing:.04em}}.desc{{font-weight:700;line-height:1.55}}'''
CHK = f'<svg viewBox="0 0 24 24" width="26" height="26"><circle cx="12" cy="12" r="12" fill="{RED}"/><path d="M7 12.6l3.2 3.2L17 9.2" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
V = {
1: ('白地・基準', '食べメモ1番と同じ型。白地に左ロゴ、右に名前と2行。赤は細い罫1本だけ', f'''
body{{background:#fff;align-items:center;padding:0 80px;gap:72px}}
.l{{flex:0 0 420px;display:flex;justify-content:center}}.l img{{width:400px}}
.r .rule{{width:56px;height:6px;background:{RED};margin:26px 0}}''',
f'''<div class="l"><img src="{LOGO}"></div><div class="r"><div class="name" style="font-size:64px">よみきき</div>
<div class="sub" style="font-size:24px;margin-top:10px">ポッドキャストの確認ツール</div><div class="rule"></div>
<div class="desc" style="font-size:31px">{L1}<br>{L2}</div></div>'''),
2: ('白黒の二分割', '左半分を白でロゴ、右半分を黒で説明。境目は画面のちょうど真ん中', f'''
.l{{width:600px;background:#fff;display:flex;align-items:center;justify-content:center}}.l img{{width:420px}}
.r{{width:600px;background:{INK};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px}}''',
f'''<div class="l"><img src="{LOGO}"></div><div class="r"><div class="name" style="font-size:60px">よみきき</div>
<div class="sub" style="font-size:22px;margin-top:10px;color:#fff;opacity:.7">ポッドキャストの確認ツール</div>
<div class="desc" style="font-size:28px;margin-top:40px">{L1}<br>{L2}</div></div>'''),
3: ('白赤の二分割', '2番の右を赤にした版。ロゴのイヤーパッドの赤と同じ色で面を塗る', f'''
.l{{width:600px;background:#fff;display:flex;align-items:center;justify-content:center}}.l img{{width:420px}}
.r{{width:600px;background:{RED};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px}}''',
f'''<div class="l"><img src="{LOGO}"></div><div class="r"><div class="name" style="font-size:60px">よみきき</div>
<div class="sub" style="font-size:22px;margin-top:10px;color:#fff;opacity:.8">ポッドキャストの確認ツール</div>
<div class="desc" style="font-size:28px;margin-top:40px">{L1}<br>{L2}</div></div>'''),
4: ('生成り地・3点', 'コックピットの地色（#F7F5F3）。説明を食べメモ式のチェック3行に分ける', f'''
body{{background:#F7F5F3;align-items:center;padding:0 80px;gap:72px}}
.l{{flex:0 0 420px;display:flex;justify-content:center}}.l img{{width:400px}}
.f{{list-style:none;display:flex;flex-direction:column;gap:18px;margin-top:36px}}.f li{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:28px}}''',
f'''<div class="l"><img src="{LOGO}"></div><div class="r"><div class="name" style="font-size:64px">よみきき</div>
<div class="sub" style="font-size:24px;margin-top:10px">ポッドキャストの確認ツール</div>
<ul class="f"><li>{CHK}公開待ちの音源を聴く</li><li>{CHK}書き起こしを読む</li><li>{CHK}公開前に最終確認</li></ul></div>'''),
5: ('白地・説明が主役', '名前は小さく添えて、2行の説明を見出しの大きさで組む。下に黒帯でツール名', f'''
body{{background:#fff;flex-direction:column}}.m{{flex:1;display:flex;align-items:center;padding:0 80px;gap:64px}}
.l{{flex:0 0 380px;display:flex;justify-content:center}}.l img{{width:360px}}
.foot{{height:84px;background:{INK};color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 80px;font-weight:700;font-size:24px;letter-spacing:.04em}}
.foot i{{width:14px;height:14px;border-radius:50%;background:{RED};display:inline-block;margin-right:14px}}''',
f'''<div class="m"><div class="l"><img src="{LOGO}"></div><div class="r">
<div class="sub" style="font-size:24px">公開前のポッドキャストに</div>
<div class="desc" style="font-size:40px;margin-top:20px;line-height:1.5">音源を聴いて<br>書き起こしを読んで<br>最終確認する</div></div></div>
<div class="foot"><span><i></i>よみきき</span><span style="font-weight:600;opacity:.75">ポッドキャストの確認ツール</span></div>'''),
}
cards = ''
for n, (name, note, css, body) in V.items():
    h = R/f'src/v{n}.html'
    h.write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>')
    png = R/f'out/ogp{n}.png'
    subprocess.run([CHROME, '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1200,630',
                    f'--screenshot={png}', h.as_uri()], check=True, capture_output=True)
    cards += f'''<section class="c"><h2><b>{n}</b>{name}</h2><p>{note}</p><img src="out/ogp{n}.png" width="1200" height="630" alt="案{n}">
<div class="share"><div class="sheet"><img src="out/ogp{n}.png" alt=""><div class="meta"><strong>{TITLE}</strong><em>{DESC}</em></div></div><small>共有したときの見え方</small></div></section>'''
(R/'index.html').write_text(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>よみきき OGP画像 5案</title><meta property="og:title" content="よみきき OGP画像 5案"><meta property="og:image" content="https://yukitchy.github.io/mina-yomikiki-ogp-01/out/ogp1.png">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="src/logo.png">
<style>body{{margin:0;background:#F7F5F3;color:#111;font-family:"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif}}
.top,.c{{max-width:1240px;margin:0 auto;padding:32px}}.top h1{{font-size:26px;margin:0 0 8px}}.top p{{margin:4px 0;color:#555;font-size:14px}}
.c{{border-top:2px solid #111}}.c h2{{display:flex;align-items:center;gap:14px;font-size:22px;margin:0 0 6px}}
.c h2 b{{background:#B12117;color:#fff;width:40px;height:40px;display:grid;place-items:center;font-size:20px}}.c p{{margin:0 0 16px;color:#555;font-size:14px}}
.c>img{{width:100%;height:auto;display:block;box-shadow:0 0 0 1px #ddd}}
.share{{margin-top:16px;display:flex;align-items:flex-end;gap:12px}}.sheet{{width:360px;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px #ddd}}
.sheet img{{width:100%;display:block}}.meta{{padding:10px 14px 12px;display:grid;gap:3px}}.meta span{{font-size:12px;color:#888}}.meta strong{{font-size:15px}}
.meta em{{font-style:normal;font-size:12px;color:#666;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}.share small{{color:#888;font-size:13px}}
@media(max-width:600px){{.top,.c{{padding:20px 16px}}.sheet{{width:100%}}.share{{flex-direction:column;align-items:flex-start}}}}</style></head><body>
<div class="top"><h1>よみきき OGP画像 5案</h1><p>左半分にロゴ（案5 ヘッドホンと本）、右半分にサービスの説明。食べメモの「基準・整列版」と同じ構図です。</p>
<p>タイトル（決定）: {TITLE}　／　説明文: {DESC}</p><p>番号で選んでください。選んだ案を本番の og:image に入れます（ファイル名は新しくしてキャッシュを切ります）。</p></div>
{cards}</body></html>''')
