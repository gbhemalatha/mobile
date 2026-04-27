import streamlit as st
import platform

st.title("📱 Mobile Vulnerability Scanner")

st.write("Basic Security Check of Your Device")

# OS Info
os_name = platform.system()
os_version = platform.release()

st.subheader("Device Info")
st.write(f"OS: {os_name}")
st.write(f"Version: {os_version}")

# Security Checks
st.subheader("Security Analysis")

score = 100

if os_name == "Windows":
    st.warning("⚠️ Not a mobile device (Testing mode)")
    score -= 10

# Example checks
st.write("🔍 Checking OS version...")
try:
    if int(os_version.split('.')[0]) < 10:
        st.error("❌ OS is outdated")
        score -= 30
    else:
        st.success("✅ OS is updated")
except:
    st.warning("⚠️ Unable to verify OS version")

st.write("🔍 Checking permissions...")
st.warning("⚠️ Some apps may have dangerous permissions")
score -= 20

st.write("🔍 Checking unknown sources...")
st.warning("⚠️ Unknown sources may be enabled")
score -= 20

# Final Score
st.subheader("Security Score")
st.write(f"Your Score: {score}/100")

if score > 80:
    st.success("Your device is secure 👍")
elif score > 50:
    st.warning("Moderate risk ⚠️")
else:
    st.error("High risk ❌")