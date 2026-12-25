import streamlit as st

st.set_page_config(
    page_title="ຄຳດີ--ລາວ | Streamlit Test",
    page_icon="🌿",
    layout="centered",
)

st.title("🌿 ຄຳດີ--ລາວ (Khamdee--Lao)")
st.caption("ໜ້າທົດສອບການ Deploy ແອັບ Streamlit")

episode = st.selectbox(
    "ເລືອກຕອນ (1–10)",
    [f"ຕອນທີ {i}" for i in range(1, 11)],
)

character = st.radio(
    "ຕົວລະຄອນຫຼັກໃນສາກ",
    ["ຄຳດີ", "ແມ່ຂອງຄຳດີ"],
    horizontal=True,
)

dialogue = st.text_area(
    "ຂຽນບົດສົນທະນາທົດສອບ",
    placeholder="ພິມບົດສົນທະນາໃນປ່າຢູ່ບ່ອນນີ້...",
)

if st.button("ບັນທຶກຕົວຢ່າງສາກ", type="primary"):
    if dialogue.strip():
        st.success("ບັນທຶກຕົວຢ່າງສຳເລັດແລ້ວ!")
        st.markdown(f"**{episode}** — **{character}:**")
        st.info(dialogue.strip())
    else:
        st.warning("ກະລຸນາພິມບົດສົນທະນາກ່ອນ.")
