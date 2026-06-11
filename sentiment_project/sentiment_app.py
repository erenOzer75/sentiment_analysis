import streamlit as st
from transformers import pipeline

# Başlık
st.title("🧠 Duygu Analizi Uygulaması")
st.write("Bir metin gir, yapay zeka olumlu mu olumsuz mu söylesin!")

# Modeli yükle
classifier = pipeline("sentiment-analysis")

# Kullanıcıdan metin al
user_input = st.text_area("Metin gir:")

# Butona basınca analiz et
if st.button("Analiz Et"):
    result = classifier(user_input)[0]
    st.write(f"Sonuç: {result['label']} (Skor: {result['score']:.2f})")