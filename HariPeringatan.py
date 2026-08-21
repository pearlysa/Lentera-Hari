import streamlit as st

# Mengatur judul halaman
st.set_page_config(page_title="Bot Hari Peringatan", page_icon="🗓️")
st.title("🗓️ Chatbot Info Hari Peringatan")
st.caption("Tanyakan bulan tertentu (misal: 'Agustus') atau hari spesifik (misal: 'Hari Pahlawan').")

# Data sederhana hari peringatan (kamus data)
data_hari_bulan = {
    "januari": "- 1 Januari: Tahun Baru Masehi",
    "februari": "- 14 Februari: Hari Valentine",
    "maret": "- 8 Maret: Hari Perempuan Internasional\n- 22 Maret: Hari Air Sedunia",
    "april": "- 21 April: Hari Kartini\n- 22 April: Hari Bumi",
    "mei": "- 1 Mei: Hari Buruh\n- 2 Mei: Hari Pendidikan Nasional\n- 20 Mei: Hari Kebangkitan Nasional",
    "juni": "- 1 Juni: Hari Lahir Pancasila\n- 5 Juni: Hari Lingkungan Hidup",
    "juli": "- 23 Juli: Hari Anak Nasional",
    "agustus": "- 17 Agustus: Hari Proklamasi Kemerdekaan RI",
    "september": "- 9 September: Hari Olahraga Nasional",
    "oktober": "- 1 Oktober: Hari Kesaktian Pancasila\n- 28 Oktober: Hari Sumpah Pemuda",
    "november": "- 10 November: Hari Pahlawan\n- 25 November: Hari Guru Nasional",
    "desember": "- 22 Desember: Hari Ibu\n- 25 Desember: Hari Raya Natal"
}

# Menyimpan riwayat percakapan
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Halo! Saya bot Hari Peringatan. Coba ketik 'Agustus' atau 'Kapan Hari Kartini?'"}]

# Menampilkan riwayat chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Menerima input pengguna
if prompt := st.chat_input("Tulis pertanyaan Anda di sini..."):
    # Tampilkan input pengguna
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Logika sederhana chatbot
    teks_kecil = prompt.lower()
    respon = "Maaf, saya tidak menemukan informasi tersebut. Coba sebutkan nama bulan (contoh: 'Mei') atau kata kunci seperti 'Pahlawan'."

    # Cek berdasarkan bulan
    for bulan, info in data_hari_bulan.items():
        if bulan in teks_kecil:
            respon = f"Berikut hari peringatan penting di bulan **{bulan.capitalize()}**:\n{info}"
            break
    
    # Cek berdasarkan kata kunci spesifik
    if "pahlawan" in teks_kecil:
        respon = "Hari Pahlawan diperingati setiap tanggal **10 November**."
    elif "kartini" in teks_kecil:
        respon = "Hari Kartini diperingati setiap tanggal **21 April**."
    elif "kemerdekaan" in teks_kecil or "proklamasi" in teks_kecil:
        respon = "Hari Kemerdekaan RI jatuh pada tanggal **17 Agustus**."
    elif "pendidikan" in teks_kecil:
        respon = "Hari Pendidikan Nasional diperingati pada tanggal **2 Mei**."

    # Tampilkan respon bot
    st.session_state.messages.append({"role": "assistant", "content": respon})
    with st.chat_message("assistant"):
        st.markdown(respon)