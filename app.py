import streamlit as st
import zipfile
import re

st.set_page_config(page_title="EJLOG", layout="centered")

# ================= TITLE =================
st.title("💰 EJLOG SERIAL MONEY CHECKER")

# ================= INPUT =================
uploaded_file = st.file_uploader("Upload ZIP EJLOG", type=["zip"])
serial = st.text_input("Serial Money")

# ================= FUNCTION =================
def cari_serial(zip_bytes, serial):
    store = []
    dispense = []

    with zipfile.ZipFile(zip_bytes) as z:
        for nama_file in z.namelist():
            try:
                text = z.read(nama_file).decode("utf-8", errors="ignore")
                lines = text.splitlines()

                current_date = None

                for i, line in enumerate(lines):

                    # ambil tanggal
                    if re.search(r"\d{1,2}/\d{1,2}/\d{4}", line):
                        current_date = line.strip()

                    block = " ".join(lines[i:i+30]).upper()

                    # STORE NOTE
                    if "STORED NOTE" in line.upper() and serial.upper() in block:
                        store.append(current_date)

                    # DISPENSE NOTE
                    if "DISPENSED NOTE" in line.upper() and serial.upper() in block:
                        dispense.append(current_date)

            except:
                pass

    return store, dispense


# ================= SEARCH BUTTON =================
if st.button("🔍 CARI SERIAL"):

    if not uploaded_file:
        st.warning("Silakan upload file ZIP dulu")
        st.stop()

    if not serial:
        st.warning("Masukkan serial terlebih dahulu")
        st.stop()

    store, dispense = cari_serial(uploaded_file, serial)

    st.markdown("---")

    # ================= STORE NOTE =================
    st.write("STORE NOTE")
    if store:
        for t in store:
            st.write("•", t)
    else:
        st.write("• Tidak ditemukan")

    st.write("")

    # ================= DISPENSE NOTE =================
    st.write("DISPENSE NOTE")
    if dispense:
        for t in dispense:
            st.write("•", t)
    else:
        st.write("• Tidak ditemukan")

    st.markdown("---")
