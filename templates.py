CSS = """:root{--p:#2563eb;--bg:#f4f6fb;--tx:#111827;--mu:#6b7280;--bd:#e5e7eb}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--tx);font:clamp(15px,.4vw + 14px,17px)/1.5 Inter,system-ui,sans-serif}
a{color:var(--p)}:focus-visible{outline:3px solid #93c5fd;outline-offset:2px}
.shell{display:flex;min-height:100vh}.side{display:none}
.main{flex:1;min-width:0;max-width:1040px;margin:0 auto;padding:20px 16px calc(96px + env(safe-area-inset-bottom))}
.top{display:flex;align-items:center;gap:10px;margin:0 0 16px;font-size:clamp(22px,3vw,30px)}
.back{width:40px;height:40px;display:grid;place-items:center;border-radius:12px;background:#fff;text-decoration:none;box-shadow:0 1px 2px #0001}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));margin-bottom:16px}.span2{grid-column:1/-1}
.card{background:#fff;border-radius:16px;padding:16px 18px;display:block;color:inherit;text-decoration:none;box-shadow:0 1px 2px #0001}
a.card:hover{box-shadow:0 4px 14px #2563eb22}
.hero{background:linear-gradient(135deg,#2563eb,#1d4ed8);color:#fff;border-radius:20px;padding:22px}
.big{font-size:1.3em;font-weight:700}.hero .big{font-size:clamp(30px,5vw,44px)}
.muted{color:var(--mu);font-size:.85em}.hero .muted{color:#dbeafe}
.row{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:8px 0;flex-wrap:wrap}.grow{flex:1}
.btn{display:block;text-align:center;background:var(--p);color:#fff;padding:14px 20px;min-height:48px;border-radius:12px;font:inherit;font-weight:700;text-decoration:none;border:0;width:100%;cursor:pointer;margin-bottom:8px}
.btn:hover{background:#1d4ed8}.btn:disabled{background:#9ca3af;cursor:not-allowed}
.btn.alt{background:#fff;color:var(--p);border:1px solid var(--p)}.btn.white{background:#fff;color:var(--p);width:auto;margin:0}
.bar{background:var(--bd);height:10px;border-radius:5px;overflow:hidden}.bar i{display:block;height:100%;background:var(--p);border-radius:5px}
.badge{font-size:.75em;font-weight:700;padding:4px 10px;border-radius:99px;white-space:nowrap}
.PAID,.SUCCESS,.ok{background:#dcfce7;color:#166534}.PENDING,.UNPAID,.warn{background:#fef3c7;color:#92400e}.bad{background:#fee2e2;color:#991b1b}
.chip{display:inline-block;font-size:.85em;font-weight:600;padding:4px 12px;border-radius:99px}
.quick{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px}
.quick a{text-align:center;text-decoration:none;font-size:.8em;color:var(--tx);padding:10px 4px;border-radius:12px;background:var(--bg)}.quick b{font-size:1.6em;display:block}
.steps{display:flex;gap:8px;margin:0 0 20px;padding:0;list-style:none}
.steps li{flex:1;text-align:center;font-size:.85em;color:var(--mu);border-top:4px solid var(--bd);padding-top:6px}.steps li.on{color:var(--p);border-color:var(--p);font-weight:600}
.toast{background:#dcfce7;color:#166534;padding:12px 16px;border-radius:12px;margin-bottom:16px}
.empty{text-align:center;color:var(--mu);padding:28px 8px}.empty b{display:block;font-size:2.2em}
label{font-weight:500}
input,textarea{width:100%;padding:12px;min-height:46px;border:1px solid var(--bd);border-radius:12px;font:inherit;margin:4px 0 12px;background:#fff}
input[type=checkbox]{width:22px;height:22px;min-height:0;margin:0;accent-color:var(--p)}
.item{cursor:pointer;border-top:1px solid var(--bd);gap:14px;flex-wrap:nowrap}
details.card summary{cursor:pointer;font-weight:600}details.card p{margin-bottom:0}
.cta{position:sticky;bottom:calc(68px + env(safe-area-inset-bottom));padding:12px 0 4px;background:linear-gradient(transparent,var(--bg) 35%);margin-top:8px}
.tabs{position:fixed;bottom:0;left:0;right:0;display:flex;background:#fff;border-top:1px solid var(--bd);padding:6px 0 calc(6px + env(safe-area-inset-bottom));z-index:5}
.tabs a{flex:1;text-align:center;font-size:11px;font-weight:500;color:var(--mu);text-decoration:none}.tabs a.on{color:var(--p)}.tabs b{display:block;font-size:20px}
.auth{min-height:100vh;display:grid;place-items:center;padding:16px}.auth .card{width:100%;max-width:420px;padding:28px 24px}
@media(min-width:900px){
.side{display:flex;flex-direction:column;gap:4px;width:250px;flex:none;position:sticky;top:0;height:100vh;background:#fff;border-right:1px solid var(--bd);padding:24px 14px}
.brand{font-weight:700;font-size:1.2em}.side .who{margin:0 0 16px}
.side a{display:flex;gap:10px;align-items:center;padding:11px 14px;border-radius:12px;text-decoration:none;color:var(--tx);font-weight:500}
.side a:hover{background:var(--bg)}.side a.on{background:#dbeafe;color:var(--p)}.side .out{margin-top:auto;color:#b91c1c}
.tabs{display:none}.main{padding:32px 40px 48px}
.cta{position:static;background:none;display:flex;justify-content:flex-end}.cta .btn{width:auto;min-width:240px}}
@media print{.side,.tabs,.cta,.noprint{display:none!important}.main{padding:0}}"""

def page(body): return '{% extends "base.html" %}{% block body %}' + body + '{% endblock %}'
def auth(body): return '{% extends "base.html" %}{% block auth %}' + body + '{% endblock %}'

TEMPLATES = {
"base.html": """{% set MENU=[('dashboard','🏠','Beranda'),('detail','📄','Tagihan'),('riwayat','🕘','Riwayat'),('progres','📈','Progres'),('notif','🔔','Notifikasi'),('bantuan','💬','Bantuan')] %}<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#2563eb"><title>{{ title }} · Tagihan Kuliah</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"><style>""" + CSS + """</style><body>
{% if user %}<div class="shell"><aside class="side"><div class="brand">🎓 Tagihan Kuliah</div><div class="muted who">{{ user }}</div>
{% for ep,ic,lb in MENU %}<a class="{{ 'on' if nav==ep }}" href="{{ url_for(ep) }}"><b>{{ ic }}</b>{{ lb }}</a>{% endfor %}<a class="out" href="{{ url_for('logout') }}"><b>🚪</b>Keluar</a></aside>
<main class="main"><h1 class="top">{% if back %}<a class="back" href="{{ url_for(back) }}" aria-label="Kembali">←</a>{% endif %}{{ title }}</h1>
{% if step %}<ol class="steps">{% for n,l in [(1,'1. Pilih item'),(2,'2. Metode'),(3,'3. Review')] %}<li class="{{ 'on' if n<=step }}">{{ l }}</li>{% endfor %}</ol>{% endif %}
{% for x in get_flashed_messages() %}<div class="toast" role="status">✅ {{ x }}</div>{% endfor %}{% block body %}{% endblock %}</main></div>
<nav class="tabs">{% for ep,ic,lb in MENU if ep!='progres' %}<a class="{{ 'on' if nav==ep }}" href="{{ url_for(ep) }}"><b>{{ ic }}</b>{{ lb }}</a>{% endfor %}</nav>
{% else %}<div class="auth"><div class="card">{% block auth %}{% endblock %}</div></div>{% endif %}
<script>addEventListener('submit',e=>{const b=e.submitter;if(b){setTimeout(()=>{b.disabled=true;b.textContent='Memproses…'},0)}});setTimeout(()=>document.querySelectorAll('.toast').forEach(t=>t.remove()),5000)</script></body></html>""",

"login.html": auth("""<div style="text-align:center;font-size:2.4em">🎓</div><h1 style="text-align:center;margin:4px 0;font-size:1.5em">Tagihan Kuliah</h1><p class="muted" style="text-align:center">Masuk dengan NIM Anda untuk melihat dan membayar tagihan.</p>
<form method="post">{% if err %}<div class="chip bad" role="alert" style="display:block;margin-bottom:12px">{{ err }}</div>{% endif %}
<label for="nim">NIM</label><input id="nim" name="nim" inputmode="numeric" autocomplete="username" required autofocus>
<label for="pw">Kata sandi</label><input id="pw" name="password" type="password" autocomplete="current-password" required>
<label class="row" style="justify-content:flex-start"><input type="checkbox" onclick="pw.type=this.checked?'text':'password'"> Tampilkan kata sandi</label><button class="btn">Masuk</button></form>
<p class="muted" style="text-align:center">Akun contoh: NIM 210000001 atau 210000101–210000140 · kata sandi mahasiswa123</p>"""),

"dashboard.html": page("""<div class="grid"><section class="hero span2"><div class="muted">Halo, {{ m.nama.split()[0] }} 👋</div><div class="muted">Total tagihan Anda</div><div class="big">{{ t.total|rp }}</div>
<div class="row"><div>{% if t.tg %}<small>Tenggat {{ t.tg|tgl }}</small><br><span class="chip {{ tone }}">{{ pesan }}</span>{% else %}<span class="chip ok">🎉 Semua tagihan lunas</span>{% endif %}</div>
{% if t.total %}<a class="btn white" href="{{ url_for('pilih') }}">Bayar sekarang</a>{% endif %}</div></section>
<a class="card" href="{{ url_for('progres') }}"><div class="row"><b>Ringkasan cicilan</b><span>Lihat ›</span></div><div class="row"><span class="muted">Cicilan per bulan</span><b>{{ c.per_bulan|rp }}</b></div>
<div class="row"><span class="muted">Angsuran ke</span><b>{{ c.angsuran_ke }} dari {{ c.total_angsuran }}</b></div><div class="bar"><i style="width:{{ pc }}%"></i></div></a>
<div class="card"><b>Pintasan</b><div class="quick"><a href="{{ url_for('detail') }}"><b>📄</b>Rincian</a><a href="{{ url_for('riwayat') }}"><b>🕘</b>Riwayat</a><a href="{{ url_for('progres') }}"><b>📈</b>Progres</a><a href="{{ url_for('bantuan') }}"><b>💬</b>Bantuan</a></div></div></div>"""),

"detail.html": page("""<div class="grid"><div class="card"><span class="muted">Total belum dibayar</span><div class="big" style="font-size:2em">{{ tot|rp }}</div>
{% if not tot %}<span class="chip ok">🎉 Semua tagihan lunas</span>{% endif %}</div>
<div class="card"><b>Rincian biaya</b>{% for x in r %}<div class="row"><span>{{ x.kategori }}<br><small class="muted">Tenggat {{ x.tenggat|tgl }}</small></span><span style="text-align:right">{{ x.jumlah|rp }}<br>{{ x.status|badge }}</span></div>{% endfor %}</div></div>
{% if tot %}<div class="cta"><a class="btn" href="{{ url_for('pilih') }}">Bayar sekarang</a></div>{% endif %}"""),

"pilih.html": page("""{% if err %}<div class="chip bad" role="alert">{{ err }}</div>{% endif %}
<form id="f" method="post"><div class="card">{% if r %}<label class="row"><input type="checkbox" id="pa"><b class="grow">Pilih semua</b></label>{% endif %}
{% for x in r %}<label class="row item"><input type="checkbox" name="ids" value="{{ x.id }}" data-a="{{ x.jumlah }}"><span class="grow">{{ x.kategori }}<br><small class="muted">Tenggat {{ x.tenggat|tgl }}</small></span><b>{{ x.jumlah|rp }}</b></label>
{% else %}<div class="empty"><b>🎉</b>Semua tagihan sudah lunas.<br><br><a class="btn" href="{{ url_for('dashboard') }}">Kembali ke beranda</a></div>{% endfor %}</div></form>
{% if r %}<div class="card row"><span>Total dipilih</span><b id="tot" class="big">Rp 0</b></div>
<div class="cta"><button form="f" id="go" class="btn" disabled>Lanjut ke metode pembayaran</button></div>
<script>const cs=[...document.querySelectorAll('[data-a]')];function upd(){let s=0,n=0;cs.forEach(e=>{if(e.checked){s+=+e.dataset.a;n++}});tot.textContent='Rp '+s.toLocaleString('id-ID');go.disabled=!n;pa.checked=n==cs.length}
f.onchange=e=>{if(e.target.id=='pa')cs.forEach(c=>c.checked=pa.checked);upd()};upd()</script>{% endif %}"""),

"metode.html": page("""<p class="muted">Pilih cara pembayaran yang paling nyaman. Anda masih bisa kembali untuk mengubah item.</p>
<div class="grid"><a class="card" href="{{ url_for('metode', m='E-Wallet') }}"><div style="font-size:2em">💳</div><b>E-Wallet</b><br><span class="muted">Bayar cepat lewat dompet digital.</span></a>
<a class="card" href="{{ url_for('metode', m='Bank Transfer') }}"><div style="font-size:2em">🏦</div><b>Bank Transfer</b><br><span class="muted">Transfer melalui rekening bank.</span></a></div>"""),

"review.html": page("""<p class="muted">Periksa kembali sebelum membayar.</p><div class="grid"><div class="card"><b>Item yang dibayar</b>{% for x in r %}<div class="row"><span>{{ x.kategori }}</span><span>{{ x.jumlah|rp }}</span></div>{% endfor %}</div>
<div class="card"><div class="row"><span class="muted">Metode</span><b>{{ mt }}</b></div><div class="row"><span class="muted">Total bayar</span><b class="big">{{ tot|rp }}</b></div></div></div>
<form id="f" method="post"></form><div class="cta"><button form="f" class="btn">Bayar {{ tot|rp }}</button></div>"""),

"status.html": page("""<div class="card" style="text-align:center"><div style="font-size:3em">✅</div><h2 style="margin:0">Pembayaran Dikonfirmasi</h2><p class="muted">Transaksi #{{ b.id }} · {{ b.dibuat|tgl }}</p><div class="big">{{ b.total|rp }}</div><p class="muted">via {{ b.metode }}</p></div>
<div class="card"><div class="row">✅ Pembayaran diterima</div><div class="row">✅ Verifikasi pembayaran</div><div class="row">✅ Status tagihan diperbarui</div></div>
<a class="btn" href="{{ url_for('dashboard') }}">Kembali ke beranda</a><a class="btn alt" href="{{ url_for('riwayat') }}">Lihat riwayat</a><button type="button" class="btn alt noprint" onclick="print()">🖨️ Cetak bukti</button>"""),

"riwayat.html": page("""<form class="card"><label for="q">Cari pembayaran</label><div class="row" style="flex-wrap:nowrap"><input id="q" name="q" placeholder="Metode, tanggal, atau nominal" value="{{ k }}" style="margin:0"><button class="btn" style="width:auto;margin:0">Cari</button></div></form>
<p class="muted">{{ r|length }} transaksi{% if k %} untuk “{{ k }}”{% endif %}</p>
<div class="grid">{% for x in r %}<div class="card row"><div><b>{{ x.total|rp }}</b><br><span class="muted">{{ x.dibuat|tgl }} · {{ x.metode }}</span></div>{{ x.status|badge }}</div>
{% else %}<div class="card empty span2"><b>🧾</b>Belum ada transaksi.<br><br><a class="btn" href="{{ url_for('pilih') }}">Bayar tagihan</a></div>{% endfor %}</div>"""),

"progres.html": page("""<div class="grid"><div class="card"><span class="muted">Sudah terbayar</span><div class="big" style="font-size:2.4em">{{ pc }}%</div><div class="bar"><i style="width:{{ pc }}%"></i></div><p class="muted">Dari total cicilan {{ tot|rp }}</p></div>
<div class="card"><div class="row"><span>Jumlah yang dibayar</span><b>{{ by|rp }}</b></div><div class="row"><span>Jumlah tersisa</span><b>{{ (tot-by)|rp }}</b></div><div class="row"><span>Angsuran ke</span><b>{{ c.angsuran_ke }} dari {{ c.total_angsuran }}</b></div></div></div>"""),

"notif.html": page("""<div class="grid">{% for x in r %}<div class="card"><b>🔔 {{ x.judul }}</b><br><span class="muted">{{ x.isi }} · {{ x.dibuat|tgl }}</span></div>
{% else %}<div class="card empty span2"><b>🔕</b>Belum ada notifikasi.</div>{% endfor %}</div>"""),

"bantuan.html": page("""<div class="grid"><div><details class="card"><summary>Bagaimana cara membayar?</summary><p class="muted">Tekan Bayar sekarang, pilih item, pilih metode, periksa review, lalu tekan Bayar.</p></details><br>
<details class="card"><summary>Di mana bukti pembayaran?</summary><p class="muted">Buka Riwayat, atau cetak bukti di halaman status setelah membayar.</p></details><br>
<details class="card"><summary>Tagihan saya tidak sesuai</summary><p class="muted">Kirim masukan lewat formulir di samping, sertakan nama biaya dan nominalnya.</p></details></div>
<form method="post" class="card"><b>Kirim masukan</b><br><label for="s">Subjek</label><input id="s" name="subjek" maxlength="100" required><label for="ps">Pesan</label><textarea id="ps" name="pesan" rows="5" required></textarea><button class="btn">Kirim</button></form>
<form method="post" action="{{ url_for('reset') }}" class="card span2"><b>Mode uji coba</b><p class="muted">Ingin mengulang dari awal? Data tagihan akun ini dikembalikan ke kondisi awal.</p><button class="btn alt">Atur ulang data contoh</button></form></div>"""),
}
