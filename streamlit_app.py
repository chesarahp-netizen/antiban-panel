import streamlit as st
import time

st.set_page_config(page_title="Anti-Ban Panel", layout="centered")

if 'running' not in st.session_state:
    st.session_state.running = False

st.title("🛡️ Anti-Ban Protection Panel")

st.subheader("Status")
status = "Active" if st.session_state.running else "Inactive"
color = "green" if st.session_state.running else "red"
st.markdown(f"**Status:** <span style='color:{color}'>{status}</span>", unsafe_allow_html=True)

st.subheader("Settings")
c1, c2 = st.columns(2)
with c1:
    st.checkbox("Random Delays", value=True)
    st.checkbox("Human-like Mouse", value=True)
    st.checkbox("Process Protection", value=True)
with c2:
    st.checkbox("Window Stealth", value=True)
    st.checkbox("Timing Randomization", value=True)
    st.checkbox("Click Pattern Variation", value=True)

col1, col2 = st.columns(2)
with col1:
    if st.button("▶️ Start", use_container_width=True):
        st.session_state.running = True
        st.rerun()
with col2:
    if st.button("⏹️ Stop", use_container_width=True):
        st.session_state.running = False
        st.rerun()

st.info("Protection features panel")
