import os, sqlite3
from datetime import date
from functools import wraps
from flask import Flask, g, session, request, redirect, url_for, render_template, abort, flash
from jinja2 import DictLoader
from werkzeug.security import generate_password_hash, check_password_hash
from templates import TEMPLATES

app = Flask(__name__)
app.secret_key = "ganti-dengan-kunci-rahasia"
app.jinja_loader = DictLoader(TEMPLATES)
BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "tagihan.db")
BULAN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]

def seed_user(c, nim):
    c.execute("DELETE FROM pembayaran_item WHERE pembayaran_id IN (SELECT id FROM pembayaran WHERE nim=?)", (nim,))
    for t in ("pembayaran", "tagihan", "cicilan", "notifikasi", "masukan"):
        c.execute(f"DELETE FROM {t} WHERE nim=?", (nim,))
    c.executemany("INSERT INTO tagihan(nim,kategori,jumlah,tenggat,status) VALUES(?,?,?,'2026-12-31',?)",
        [(nim, "Biaya Pendidikan", 2000000, "UNPAID"), (nim, "Biaya Gedung", 1500000, "UNPAID"), (nim, "Biaya Buku", 500000, "PAID"), (nim, "Cicilan Bulanan", 400000, "UNPAID")])
    c.execute("INSERT INTO cicilan VALUES(?,400000,5,14)", (nim,))
    c.execute("INSERT INTO notifikasi(nim,judul,isi) VALUES(?,'Tenggat Pembayaran','Tenggat pembayaran 31 Des 2026')", (nim,))

def init_db():
    c = sqlite3.connect(DB)
    c.executescript(open(os.path.join(BASE, "schema.sql"), encoding="utf-8").read())
    h = generate_password_hash("mahasiswa123")
    akun = [("210000001", "Samuel Santoso")] + [(f"2100001{i:02d}", f"Responden {i:02d}") for i in range(1, 41)]
    for nim, nama in akun:
        c.execute("INSERT INTO mahasiswa VALUES(?,?,?)", (nim, nama, h))
        seed_user(c, nim)
    c.commit(); c.close()

if not os.path.exists(DB):
    init_db()

def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys=ON")
    return g.db

@app.teardown_appcontext
def close_db(_):
    d = g.pop("db", None)
    if d:
        d.close()

def q(sql, a=()):
    return db().execute(sql, a)

@app.template_filter("rp")
def rp(n):
    return "Rp " + f"{int(n):,}".replace(",", ".")

@app.template_filter("tgl")
def tgl(d):
    y, m, t = str(d)[:10].split("-")
    return f"{int(t)} {BULAN[int(m)]} {y}"

@app.template_filter("badge")
def badge(s):
    lbl = {"PAID": "LUNAS", "UNPAID": "BELUM BAYAR", "PENDING": "MENUNGGU", "SUCCESS": "BERHASIL"}
    return f'<span class="badge {s}">{lbl.get(s, s)}</span>'
app.jinja_env.autoescape = True
from markupsafe import Markup
app.template_filter("badge")(lambda s: Markup(badge.__wrapped__(s)) if hasattr(badge, "__wrapped__") else Markup(badge(s)))

@app.context_processor
def inject_user():
    if "nim" in session:
        u = q("SELECT nama FROM mahasiswa WHERE nim=?", (session["nim"],)).fetchone()
        return {"user": u["nama"] if u else ""}
    return {}

def login_required(f):
    @wraps(f)
    def w(*a, **k):
        if "nim" not in session:
            return redirect(url_for("login"))
        return f(session["nim"], *a, **k)
    return w

@app.route("/login", methods=["GET", "POST"])
def login():
    err = ""
    if request.method == "POST":
        u = q("SELECT * FROM mahasiswa WHERE nim=?", (request.form["nim"].strip(),)).fetchone()
        if u and check_password_hash(u["password_hash"], request.form["password"]):
            session.clear(); session["nim"] = u["nim"]
            return redirect(url_for("dashboard"))
        err = "NIM atau kata sandi salah."
    return render_template("login.html", title="Masuk", err=err)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/")
@login_required
def dashboard(nim):
    m = q("SELECT nama FROM mahasiswa WHERE nim=?", (nim,)).fetchone()
    t = q("SELECT COALESCE(SUM(jumlah),0) total, MIN(tenggat) tg FROM tagihan WHERE nim=? AND status<>'PAID'", (nim,)).fetchone()
    c = q("SELECT * FROM cicilan WHERE nim=?", (nim,)).fetchone()
    pc = round(c["angsuran_ke"] / c["total_angsuran"] * 100)
    sisa = (date.fromisoformat(t["tg"]) - date.today()).days if t["tg"] else None
    if sisa is None: pesan, tone = "", "ok"
    elif sisa < 0: pesan, tone = f"Terlambat {-sisa} hari", "bad"
    elif sisa == 0: pesan, tone = "Jatuh tempo hari ini", "bad"
    elif sisa <= 7: pesan, tone = f"Tinggal {sisa} hari", "warn"
    else: pesan, tone = f"{sisa} hari lagi", "ok"
    return render_template("dashboard.html", title="Ringkasan Tagihan", nav="dashboard", m=m, t=t, c=c, pc=pc, pesan=pesan, tone=tone)

@app.route("/detail")
@login_required
def detail(nim):
    r = q("SELECT * FROM tagihan WHERE nim=? ORDER BY id", (nim,)).fetchall()
    tot = sum(x["jumlah"] for x in r if x["status"] != "PAID")
    return render_template("detail.html", title="Detail Tagihan", nav="detail", r=r, tot=tot)

@app.route("/pilih", methods=["GET", "POST"])
@login_required
def pilih(nim):
    err = ""
    if request.method == "POST":
        ids = [int(i) for i in request.form.getlist("ids") if i.isdigit()]
        if ids:
            session["ids"] = ids
            return redirect(url_for("metode"))
        err = "Pilih minimal satu item."
    r = q("SELECT * FROM tagihan WHERE nim=? AND status<>'PAID' ORDER BY id", (nim,)).fetchall()
    return render_template("pilih.html", title="Pilih Item", back="dashboard", nav="detail", step=1, r=r, err=err)

@app.route("/metode")
@login_required
def metode(nim):
    if not session.get("ids"):
        return redirect(url_for("pilih"))
    m = request.args.get("m")
    if m in ("E-Wallet", "Bank Transfer"):
        session["metode"] = m
        return redirect(url_for("review"))
    return render_template("metode.html", title="Pilih Metode Pembayaran", back="pilih", nav="detail", step=2)

@app.route("/review", methods=["GET", "POST"])
@login_required
def review(nim):
    if not session.get("ids"):
        return redirect(url_for("pilih"))
    if not session.get("metode"):
        return redirect(url_for("metode"))
    ids = session["ids"]
    r = q(f"SELECT * FROM tagihan WHERE nim=? AND status<>'PAID' AND id IN ({','.join('?' * len(ids))})", [nim, *ids]).fetchall()
    if not r:
        return redirect(url_for("pilih"))
    tot, mt = sum(x["jumlah"] for x in r), session["metode"]
    if request.method == "POST":
        pid = q("INSERT INTO pembayaran(nim,metode,total) VALUES(?,?,?)", (nim, mt, tot)).lastrowid
        for x in r:
            q("INSERT INTO pembayaran_item VALUES(?,?)", (pid, x["id"]))
            q("UPDATE tagihan SET status='PAID' WHERE id=?", (x["id"],))
            if x["kategori"] == "Cicilan Bulanan":
                q("UPDATE cicilan SET angsuran_ke=MIN(angsuran_ke+1,total_angsuran) WHERE nim=?", (nim,))
        q("INSERT INTO notifikasi(nim,judul,isi) VALUES(?,?,?)", (nim, "Transaksi Berhasil", f"Pembayaran {rp(tot)} berhasil"))
        db().commit()
        session.pop("ids"); session.pop("metode")
        return redirect(url_for("status", pid=pid))
    return render_template("review.html", title="Review", back="metode", nav="detail", step=3, r=r, tot=tot, mt=mt)

@app.route("/status/<int:pid>")
@login_required
def status(nim, pid):
    b = q("SELECT * FROM pembayaran WHERE id=? AND nim=?", (pid, nim)).fetchone() or abort(404)
    return render_template("status.html", title="Status Pembayaran", nav="dashboard", b=b)

@app.route("/riwayat")
@login_required
def riwayat(nim):
    k = request.args.get("q", "")
    like = f"%{k}%"
    r = q("SELECT * FROM pembayaran WHERE nim=? AND (metode LIKE ? OR dibuat LIKE ? OR CAST(total AS TEXT) LIKE ?) ORDER BY dibuat DESC, id DESC", (nim, like, like, like)).fetchall()
    return render_template("riwayat.html", title="Riwayat Transaksi", nav="riwayat", r=r, k=k)

@app.route("/progres")
@login_required
def progres(nim):
    c = q("SELECT * FROM cicilan WHERE nim=?", (nim,)).fetchone()
    tot, by = c["per_bulan"] * c["total_angsuran"], c["per_bulan"] * c["angsuran_ke"]
    return render_template("progres.html", title="Progres Cicilan", back="dashboard", nav="dashboard", c=c, tot=tot, by=by, pc=round(by / tot * 100))

@app.route("/notif")
@login_required
def notif(nim):
    r = q("SELECT * FROM notifikasi WHERE nim=? ORDER BY dibuat DESC, id DESC", (nim,)).fetchall()
    return render_template("notif.html", title="Notifikasi", back="dashboard", nav="dashboard", r=r)

@app.route("/reset", methods=["POST"])
@login_required
def reset(nim):
    seed_user(db(), nim)
    db().commit()
    flash("Data contoh akun ini sudah diatur ulang.")
    return redirect(url_for("dashboard"))

@app.route("/bantuan", methods=["GET", "POST"])
@login_required
def bantuan(nim):
    if request.method == "POST" and request.form["subjek"].strip() and request.form["pesan"].strip():
        q("INSERT INTO masukan(nim,subjek,pesan) VALUES(?,?,?)", (nim, request.form["subjek"].strip(), request.form["pesan"].strip()))
        db().commit()
        flash("Terima kasih, masukan Anda sudah terkirim.")
        return redirect(url_for("bantuan"))
    return render_template("bantuan.html", title="Bantuan & Masukan", nav="bantuan")

if __name__ == "__main__":
    app.run(debug=True)
