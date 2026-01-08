"""
Sistem Pakar Diagnosis Kerusakan Sepeda Motor
Menggunakan Forward Chaining dengan Implementasi Manual

Author: Sistem Pakar UAS
Description: Sistem untuk mendiagnosis kerusakan sepeda motor
             berdasarkan gejala yang dialami oleh pengguna.
"""
# DEFINISI ATURAN (RULES)

RULES = [
    {
        "id": 1,
        "conditions": ["tidak_bergerak", "bunyi_ngikngik"],
        "conclusion": "Mesin Tidak Bisa Hidup - Busi Basah",
        "certainty": 95.0,
        "penyebab": "Bensin berlebihan menyebabkan busi basah sehingga tidak ada percikan api",
        "solusi": [
            "Kuras bensin di karburator",
            "Ganti busi dengan yang baru",
            "Periksa dan bersihkan jalur bahan bakar",
            "Pastikan klep tidak longgar"
        ]
    },
    {
        "id": 2,
        "conditions": ["tidak_bergerak", "tidak_ada_bensin"],
        "conclusion": "Mesin Tidak Bisa Hidup - Kehabisan Bensin",
        "certainty": 98.0,
        "penyebab": "Tangki bensin kosong atau pompa bensin tidak bekerja",
        "solusi": [
            "Isi tangki bensin",
            "Periksa komponen pompa bensin",
            "Bersihkan saringan bensin"
        ]
    },
    {
        "id": 3,
        "conditions": ["tidak_bergerak", "tidak_ada_percikan_api"],
        "conclusion": "Mesin Tidak Bisa Hidup - CDI Rusak",
        "certainty": 90.0,
        "penyebab": "CDI rusak sehingga tidak ada percikan api pada busi",
        "solusi": [
            "Ganti CDI (Capacitor Discharge Ignition)",
            "Periksa kabel-kabel kelistrikan",
            "Periksa aki dan massa body"
        ]
    },
    {
        "id": 4,
        "conditions": ["tidak_bergerak", "sulit_mesin"],
        "conclusion": "Mesin Tidak Bisa Hidup - Klep Kotor",
        "certainty": 85.0,
        "penyebab": "Klep kotor atau aus sehingga campuran udara-bensin tidak sempurna",
        "solusi": [
            "Bersihkan atau ganti klep",
            "Lakukan tune-up mesin",
            "Periksa dan ganti oli mesin"
        ]
    },
    {
        "id": 5,
        "conditions": ["tidak_bergerak", "keluar_asap_putih"],
        "conclusion": "Mesin Tidak Bisa Hidup - Oli Masuk Ruang Bakar",
        "certainty": 92.0,
        "penyebab": "Oli masuk ke ruang bakar karena ring piston aus atau seal klep bocor",
        "solusi": [
            "Ganti ring piston",
            "Bore-up atau overhaul mesin",
            "Ganti seal klep",
            "Periksa PCV valve"
        ]
    },
    {
        "id": 6,
        "conditions": ["starter_tidak_berputar"],
        "conclusion": "Kerusakan Starter - Aki Lemah",
        "certainty": 95.0,
        "penyebab": "Aki tidak cukup kuat untuk memutar starter motor",
        "solusi": [
            "Cas aki atau ganti aki baru",
            "Periksa kabel starter",
            "Bersihkan terminal aki dari korosi"
        ]
    },
    {
        "id": 7,
        "conditions": ["starter_berputar_mesin_tidak_hidup"],
        "conclusion": "Kerusakan Starter - Spul Rusak",
        "certainty": 88.0,
        "penyebab": "Spul tidak menghasilkan listrik yang cukup untuk pengapian",
        "solusi": [
            "Ganti spul (pulley generator)",
            "Periksa sistem pengapian",
            "Periksa klep dan karburator"
        ]
    },
    {
        "id": 8,
        "conditions": ["lampu_redup", "starter_lambat"],
        "conclusion": "Kelistrikan - Aki Rusak",
        "certainty": 96.0,
        "penyebab": "Aki tidak dapat menyimpan charge dengan baik",
        "solusi": [
            "Ganti aki dengan yang baru",
            "Periksa alternator/rectifier",
            "Bersihkan terminal dan periksa koneksi"
        ]
    },
    {
        "id": 9,
        "conditions": ["lampu_tidak_hidup", "sound_kejut"],
        "conclusion": "Kelistrikan - Kabel Kortsluiting",
        "certainty": 94.0,
        "penyebab": "Terjadi hubungan pendek pada sistem kelistrikan",
        "solusi": [
            "Periksa dan ganti kabel yang rusak",
            "Periksa isolasi kabel",
            "Ganti sekring yang putus"
        ]
    },
    {
        "id": 10,
        "conditions": ["aki_kering"],
        "conclusion": "Kelistrikan - Aki Kering",
        "certainty": 97.0,
        "penyebab": "Air aki berkurang atau aki sudah tidak dapat menampung charge",
        "solusi": [
            "Tambahkan air aki (untuk aki basah)",
            "Ganti aki jika sudah tua",
            "Periksa sistem pengisian"
        ]
    },
    {
        "id": 11,
        "conditions": ["mesin_panas_berlebih", "sound_kejut"],
        "conclusion": "Mesin Overheating - Radiator Rusak",
        "certainty": 91.0,
        "penyebab": "Sistem pendinginan tidak bekerja optimal",
        "solusi": [
            "Ganti radiator jika bocor",
            "Bersihkan saluran coolant",
            "Periksa water pump",
            "Ganti oli mesin"
        ]
    },
    {
        "id": 12,
        "conditions": ["mesin_panas_berlebih", "tidak_bergerak"],
        "conclusion": "Mesin Overheating - Oli Kurang",
        "certainty": 93.0,
        "penyebab": "Oli mesin kurang sehingga gesekan internal meningkat",
        "solusi": [
            "Tambahkan oli mesin sesuai takaran",
            "Periksa kebocoran oli",
            "Ganti filter oli"
        ]
    },
    {
        "id": 13,
        "conditions": ["boros_bensin", "knalpot_hitam"],
        "conclusion": "Performa Mesin - Karburator Kotor",
        "certainty": 89.0,
        "penyebab": "Campuran udara-bensin terlalu kaya (rich)",
        "solusi": [
            "Bersihkan karburator",
            "Atur campuran udara-bensin",
            "Periksa saringan udara"
        ]
    },
    {
        "id": 14,
        "conditions": ["knalpot_berasap_kuning", "bau_bensin"],
        "conclusion": "Performa Mesin - Injeksi Bermasalah",
        "certainty": 87.0,
        "penyebab": "Sistem injeksi tidak bekerja dengan optimal",
        "solusi": [
            "Bersihkan injektor",
            "Periksa sensor O2",
            "Ganti filter bahan bakar"
        ]
    },
    {
        "id": 15,
        "conditions": ["getaran_berlebih", "mesin_tidak_stabil"],
        "conclusion": "Mesin Tidak Stabil - Busi Rusak",
        "certainty": 94.0,
        "penyebab": "Busi tidak bekerja optimal pada salah satu silinder",
        "solusi": [
            "Ganti busi dengan yang baru",
            "Periksa kabel busi dan kopling",
            "Atur timing pengapian"
        ]
    },
        {
        "id": 16,
        "conditions": ["starter_lambat", "lampu_redup"],
        "conclusion": "Kelistrikan Lemah - Aki Drop",
        "certainty": 90.0,
        "penyebab": "Tegangan aki menurun sehingga starter dan lampu tidak bekerja optimal",
        "solusi": [
            "Cas aki hingga penuh",
            "Ganti aki jika usia pakai sudah lama",
            "Periksa sistem pengisian"
        ]
    },
    {
        "id": 17,
        "conditions": ["mesin_tidak_stabil", "boros_bensin"],
        "conclusion": "Performa Mesin - Setelan Karburator Tidak Tepat",
        "certainty": 86.0,
        "penyebab": "Setelan udara dan bensin tidak seimbang",
        "solusi": [
            "Setel ulang karburator",
            "Bersihkan spuyer",
            "Periksa filter udara"
        ]
    },
    {
        "id": 18,
        "conditions": ["mesin_panas_berlebih", "boros_bensin"],
        "conclusion": "Overheating - Pembakaran Tidak Efisien",
        "certainty": 88.0,
        "penyebab": "Pembakaran tidak sempurna menyebabkan panas berlebih",
        "solusi": [
            "Periksa busi",
            "Setel ulang pengapian",
            "Gunakan bensin sesuai spesifikasi"
        ]
    },
    {
        "id": 19,
        "conditions": ["getaran_berlebih", "starter_berputar_mesin_tidak_hidup"],
        "conclusion": "Sistem Pengapian - Timing Pengapian Tidak Tepat",
        "certainty": 84.0,
        "penyebab": "Timing pengapian bergeser sehingga mesin tidak bekerja stabil",
        "solusi": [
            "Setel ulang timing pengapian",
            "Periksa CDI dan pulser",
            "Lakukan tune-up menyeluruh"
        ]
    },
    {
        "id": 20,
        "conditions": ["lampu_tidak_hidup", "starter_tidak_berputar"],
        "conclusion": "Kelistrikan Total Mati - Sekring Putus",
        "certainty": 97.0,
        "penyebab": "Sekring utama putus akibat beban listrik berlebih",
        "solusi": [
            "Ganti sekring sesuai spesifikasi",
            "Periksa jalur kabel utama",
            "Pastikan tidak ada korsleting"
        ]
    },
    {
        "id": 21,
        "conditions": ["bau_bensin", "starter_berputar_mesin_tidak_hidup"],
        "conclusion": "Sistem Bahan Bakar - Banjir Bensin",
        "certainty": 89.0,
        "penyebab": "Bensin berlebih masuk ke ruang bakar",
        "solusi": [
            "Tutup keran bensin sementara",
            "Keringkan busi",
            "Periksa pelampung karburator"
        ]
    },
    {
        "id": 22,
        "conditions": ["knalpot_hitam", "mesin_tidak_stabil"],
        "conclusion": "Emisi Tidak Normal - Campuran Terlalu Kaya",
        "certainty": 85.0,
        "penyebab": "Campuran udara dan bensin terlalu banyak bensin",
        "solusi": [
            "Setel ulang campuran udara",
            "Bersihkan filter udara",
            "Periksa sensor injeksi (jika injeksi)"
        ]
    }

]
# =====================================================================
# DAFTAR GEJALA
# =====================================================================

DAFTAR_GEJALA = {
    'tidak_bergerak': 'Mesin tidak bisa hidup/sulit dihidupkan',
    'bunyi_ngikngik': 'Bunyi "ngik-ngik" dari mesin',
    'tidak_ada_bensin': 'Tidak ada bensin di tangki',
    'tidak_ada_percikan_api': 'Tidak ada percikan api pada busi',
    'sulit_mesin': 'Mesin sulit dihidupkan (crank lambat)',
    'keluar_asap_putih': 'Keluar asap putih berlebihan dari knalpot',
    'starter_tidak_berputar': 'Starter tidak berputar',
    'starter_berputar_mesin_tidak_hidup': 'Starter berputar tapi mesin tidak hidup',
    'lampu_redup': 'Lampu motor redup',
    'starter_lambat': 'Starter lambat/crank pelan',
    'lampu_tidak_hidup': 'Lampu tidak menyala',
    'sound_kejut': 'Bunyi "kejut" dari kelistrikan',
    'aki_kering': 'Aki kering/menurun',
    'mesin_panas_berlebih': 'Mesin cepat panas/overheating',
    'boros_bensin': 'Konsumsi bensin boros',
    'knalpot_hitam': 'Knalpot berwarna hitam',
    'knalpot_berasap_kuning': 'Knalpot berasap kuning/bau menyengat',
    'bau_bensin': 'Bau bensin kuat dari knalpot',
    'getaran_berlebih': 'Getaran mesin berlebihan',
    'mesin_tidak_stabil': 'Mesin tidak stabil/mati mendadak'
}
# =====================================================================
# MESIN INFERENSI (FORWARD CHAINING)
# =====================================================================

def forward_chain(gejala_input):
    """
    Melakukan inferensi menggunakan Forward Chaining.
    
    Args:
        gejala_input: Dictionary berisi gejala yang dipilih user
                     Contoh: {'tidak_bergerak': True, 'bunyi_ngikngik': True}
    
    Returns:
        list: List of dicts berisi hasil diagnosis
    """
    hasil_diagnosis = []
    
    # Iterasi melalui setiap aturan
    for rule in RULES:
        conditions = rule["conditions"]
        
        # Periksa apakah semua kondisi terpenuhi
        all_conditions_met = True
        for condition in conditions:
            if condition not in gejala_input or not gejala_input[condition]:
                all_conditions_met = False
                break
        
        # Jika semua kondisi terpenuhi, tambahkan ke hasil
        if all_conditions_met:
            hasil_diagnosis.append({
                'kerusakan': rule["conclusion"],
                'certainty_factor': rule["certainty"],
                'solusi': rule["solusi"],
                'penyebab': rule["penyebab"]
            })
    
    # Urutkan berdasarkan certainty factor (tertinggi pertama)
    hasil_diagnosis.sort(key=lambda x: x['certainty_factor'], reverse=True)
    
    return hasil_diagnosis


def diagnosis_kerusakan(gejala_input):
    """
    Fungsi utama untuk melakukan diagnosis kerusakan.
    Wrapper untuk forward_chain dengan validasi input.
    
    Args:
        gejala_input: Dictionary berisi gejala yang dipilih user
    
    Returns:
        list: List of dicts berisi hasil diagnosis
    """
    # Validasi input
    if not isinstance(gejala_input, dict):
        return []
    
    # Filter hanya gejala yang bernilai True
    filtered_input = {k: v for k, v in gejala_input.items() if v is True}
    
    # Jalankan forward chaining
    return forward_chain(filtered_input)


def get_certainty_persentase(cf):
    """
    Mengkonversi Certainty Factor ke bentuk persentase.
    
    Args:
        cf: Certainty Factor (0-100)
    
    Returns:
        str: Persentase dengan format yang mudah dibaca
    """
    if cf >= 90:
        return f"SANGAT TINGGI ({cf:.0f}%)"
    elif cf >= 70:
        return f"TINGGI ({cf:.0f}%)"
    elif cf >= 50:
        return f"SEDANG ({cf:.0f}%)"
    elif cf >= 30:
        return f"RENDAH ({cf:.0f}%)"
    else:
        return f"SANGAT RENDAH ({cf:.0f}%)"


def get_gejala_list():
    """
    Mengembalikan daftar gejala untuk ditampilkan di web.
    
    Returns:
        list: Daftar dictionary berisi id dan nama gejala
    """
    return [{'id': key, 'nama': value} for key, value in DAFTAR_GEJALA.items()]


def get_all_rules():
    """
    Mengembalikan semua aturan untuk dokumentasi.
    
    Returns:
        list: Daftar aturan
    """
    return RULES
# =====================================================================
# MAIN PROGRAM (TESTING)
# =====================================================================

if __name__ == "__main__":
    # Testing sederhana
    print("=" * 60)
    print("SISTEM PAKAR DIAGNOSIS KERUSAKAN SEPEDA MOTOR")
    print("=" * 60)
    
    # Contoh input gejala
    test_gejala = {
        'tidak_bergerak': True,
        'bunyi_ngikngik': True
    }
    
    print("\n📋 Gejala yang dipilih:")
    for key, value in test_gejala.items():
        print(f"   - {DAFTAR_GEJALA.get(key, key)}: {value}")
    
    print("\n🔍 Proses diagnosis menggunakan Forward Chaining...")
    hasil = diagnosis_kerusakan(test_gejala)
    
    if hasil:
        print(f"\n✅ Ditemukan {len(hasil)} kemungkinan kerusakan:")
        for i, h in enumerate(hasil, 1):
            print(f"\n{i}. {h['kerusakan']}")
            print(f"   Certainty Factor: {get_certainty_persentase(h['certainty_factor'])}")
            print(f"   Penyebab: {h['penyebab']}")
            print(f"   Solusi: {', '.join(h['solusi'][:2])}...")
    else:
        print("\n❌ Tidak ada diagnosis yang cocok dengan gejala yang dipilih.")
        print("   Silakan pilih kombinasi gejala yang berbeda.")

