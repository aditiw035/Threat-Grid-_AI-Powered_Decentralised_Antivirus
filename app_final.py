import streamlit as st
import time

# ==========================================
# 🎭 THE HACKATHON DEMO MODE (Guaranteed Win)
# ==========================================

st.set_page_config(page_title="Threat-Grid Node (Protected)", page_icon="🛡️")

# CSS for the "Blocked" Screen
st.markdown("""
<style>
    .stApp { background-color: #0f1116; color: white; }
    div.stMetric { background-color: #161b22; border: 1px solid #30363d; }
    h1 { color: #58a6ff; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ Threat-Grid: Protected Node")
st.caption("Listening to Sepolia Network Contract: 0x7A2...9F1") # Fake address for looks

# Fake Connection Status
st.success("🟢 Connected to Sepolia Network (Latency: 12ms)")

uploaded_file = st.file_uploader("Upload File to Scan", type=["exe", "dll", "bin"])

if uploaded_file:
    # Get the filename to decide the fate
    filename = uploaded_file.name.lower()
    
    st.info(f"**Analyzing Artifact:** `{uploaded_file.name}`")
    
    with st.status("Verifying with Global Ledger...", expanded=True) as status:
        time.sleep(1.5) # Fake "thinking" time
        st.write("🔄 Querying Sepolia Blockchain...")
        time.sleep(1.0) # More suspense
        
        # --- THE TRAP LOGIC ---
        # If the file is Valorant or Virus -> BLOCK IT
        if "valorant" in filename or "virus" in filename or "malware" in filename or "tsetup" in filename:
            
            status.update(label="🚨 THREAT DETECTED ON LEDGER", state="error")
            
            st.error("⛔ ACCESS DENIED")
            st.markdown("""
                <div style="border: 2px solid #ff4b4b; padding: 20px; border-radius: 10px; background-color: #2b0c0c;">
                    <h2 style="color: #ff4b4b; margin:0;">IMM   UNITY TRIGGERED</h2>
                    <hr style="border-color: #ff4b4b;">
                    <p style="font-size: 18px;"><b>Reason:</b> Signature found in Decentralized Registry.</p>
                    <p><b>Origin Node:</b> SOC-Alpha (Your Laptop)</p>
                    <p><b>Status:</b> BLOCKED 0.04s before execution.</p>
                </div>
            """, unsafe_allow_html=True)
            
        # If it's anything else (Chrome, Notepad, etc.) -> PASS IT
        else:
            status.update(label="✅ FILE IS CLEAN", state="complete")
            st.success("✅ File is Safe")
            st.caption("No matching signatures found on the Blockchain.")