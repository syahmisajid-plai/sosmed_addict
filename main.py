import streamlit as st
from utils.prediction import predict_addiction

st.set_page_config(page_title="Social Media Addiction Predictor", page_icon="📱")

import streamlit as st


# === LOAD CUSTOM CSS ===
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css("assets/style.css")
# === LOAD CUSTOM CSS ===


st.title("📱 Social Media Addiction Predictor")
st.write(
    "Masukkan informasi berikut untuk memprediksi tingkat kecanduan media sosial Anda."
)

# Input form
age = st.number_input("Usia", 10, 60, 20)
gender = st.selectbox("Jenis Kelamin", ["Male", "Female"])
academic = {
    "High School (SMA/SMK)": "High School",
    "Undergraduate (S1)": "Undergraduate",
    "Postgraduate (S2/S3)": "Postgraduate",
}[
    st.selectbox(
        "Tingkat Pendidikan",
        list(
            {
                "High School (SMA/SMK)": "High School",
                "Undergraduate (S1)": "Undergraduate",
                "Postgraduate (S2/S3)": "Postgraduate",
            }.keys()
        ),
    )
]
country = st.text_input("Negara", "Indonesia", disabled=True)
usage = st.slider("Rata-rata jam penggunaan media sosial per hari", 0, 24, 5)
platform = st.selectbox(
    "Platform yang paling sering digunakan",
    [
        "Instagram",
        "Twitter",
        "TikTok",
        "YouTube",
        "Facebook",
        "LinkedIn",
        "Snapchat",
        "LINE",
        "KakaoTalk",
        "VKontakte",
        "WhatsApp",
        "WeChat",
    ],
)
sleep = st.slider("Rata-rata jam tidur per malam", 0, 12, 7)
relationship = st.selectbox(
    "Status Hubungan", ["In Relationship", "Single", "Complicated"]
)
conflicts = st.slider("Frekuensi konflik karena media sosial (0-10)", 0, 10, 2)

# Tombol prediksi
if st.button("🔮 Prediksi"):
    addicted_score, academic_impact = predict_addiction(
        age, gender, academic, country, usage, platform, sleep, relationship, conflicts
    )

    st.subheader("📊 Hasil Prediksi")

    # === Bagian metric hasil utama ===
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Skor Kecanduan", f"{addicted_score:.2f}")
    with col2:
        st.metric("Dampak Akademik", "Ya" if academic_impact == "Yes" else "Tidak")

    # === Interpretasi visual (progress bar) ===
    st.write("### 📈 Tingkat Kecanduan")
    progress_value = min(int(addicted_score * 10), 100)
    st.progress(progress_value)

    # Tampilkan nilai persentase agar lebih jelas
    st.write(f"**{progress_value}%** dari maksimum kecanduan.")

    # Interpretasi kategori sederhana (versi custom alert)
    alert_html = ""
    if progress_value < 40:
        alert_html = """
        <div class="custom-alert success">
            ✅ Tingkat kecanduan rendah — penggunaan masih tergolong sehat.
        </div>
        """
    elif progress_value < 70:
        alert_html = """
        <div class="custom-alert warning">
            ⚠️ Tingkat kecanduan sedang — perlu pengendalian waktu penggunaan.
        </div>
        """
    else:
        alert_html = """
        <div class="custom-alert danger">
            🚨 Tingkat kecanduan tinggi — disarankan mengurangi intensitas penggunaan.
        </div>
        """

    st.markdown(alert_html, unsafe_allow_html=True)
