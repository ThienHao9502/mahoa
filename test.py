import streamlit as st

ma1 = "aàáảãạăằắẳẵặâầấẩẫậbcdđeèéẻẽẹêềếểễệghiiìíỉĩịiklmnòóỏõọôồốổỗộơờớởỡợpqrstuùúủũụưừứửữựvxyỳýỷỹỵ"
ma2 = ma1[::-1]

ma3 = "0123456789"
ma4 = "9876543210"

def ma_hoa(text):
    kq = ""
    for i in text.lower():
        if i in ma1:
            kq += ma2[ma1.index(i)]
        elif i in ma3:
            kq += ma4[ma3.index(i)]
        else:
            kq += i
    return kq

def giai_ma(text):
    kq = ""
    for i in text.lower():
        if i in ma2:
            kq += ma1[ma2.index(i)]
        elif i in ma4:
            kq += ma3[ma4.index(i)]
        else:
            kq += i
    return kq

st.title("🔐 Mã Hóa / Giải Mã Tiếng Việt")


text = st.text_area("Nhập nội dung")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔒 Mã hóa"):
        st.text_area("Kết quả", ma_hoa(text), height=200)

with col2:
    if st.button("🔓 Giải mã"):
        st.text_area("Kết quả", giai_ma(text), height=200)