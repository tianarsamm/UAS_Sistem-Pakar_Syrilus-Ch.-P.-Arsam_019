"""
Flask Web Application - Sistem Pakar Diagnosis Kerusakan Sepeda Motor

Author: Sistem Pakar UAS
Description: Web interface untuk sistem pakar diagnosis kerusakan motor
"""

from flask import Flask, render_template, request, redirect, url_for
from expert_system import (
    diagnosis_kerusakan,
    get_gejala_list,
    get_certainty_persentase
)

app = Flask(__name__)


# =========================
# LANDING PAGE
# =========================
@app.route("/")
def landing():
    return render_template("landing.html", title="Sistem Pakar Motor")


# =========================
# HALAMAN DIAGNOSA (GET)
# =========================
@app.route("/diagnosa", methods=["GET"])
def diagnosa_form():
    return render_template(
        "index.html",
        gejala_list=get_gejala_list(),
        title="Sistem Pakar Diagnosis Kerusakan Sepeda Motor"
    )


# =========================
# PROSES DIAGNOSA (POST)
# =========================
@app.route("/diagnosa", methods=["POST"])
def diagnosa_proses():
    gejala_input = {key: True for key in request.form.keys()}

    hasil_diagnosis = diagnosis_kerusakan(gejala_input)

    return render_template(
        "index.html",
        gejala_list=get_gejala_list(),
        hasil_diagnosis=hasil_diagnosis,
        gejala_input=gejala_input,
        get_certainty_persentase=get_certainty_persentase,
        title="Hasil Diagnosis - Sistem Pakar Motor"
    )


# =========================
# ABOUT PAGE
# =========================
@app.route("/about")
def about():
    return render_template("about.html", title="Tentang Sistem")


# =========================
# RESET FORM
# =========================
@app.route("/reset")
def reset():
    return redirect(url_for("diagnosa_form"))


# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    print("=" * 60)
    print("SISTEM PAKAR DIAGNOSIS KERUSAKAN SEPEDA MOTOR")
    print("=" * 60)
    print("📍 Server: http://127.0.0.1:5000")
    print("🛑 Ctrl+C untuk menghentikan server")
    print("=" * 60)

    app.run(debug=True)
