import streamlit as st
import smtplib
import ssl
import os
from email.message import EmailMessage

# --- PAGE CONFIG ---
st.set_page_config(page_title="Saubhagya Portfolio", layout="centered")

# --- PREMIUM DARK UI ---
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.stButton>button {
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
    background-color: #1f77ff;
    color: white;
}
.stTextInput>div>div>input, .stTextArea>div>div>textarea {
    border-radius: 10px;
    background-color: #1c1f26;
    color: white;
    border: 1px solid #333;
    padding: 8px;
}
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title("💼 Saubhagya AI Portfolio")
st.caption("AI Automation | Chatbots | Business Solutions")
st.write("I help businesses automate & scale 🚀")

st.divider()

# --- BUTTONS ---
col1, col2 = st.columns(2)

with col1:
    if st.button("💼 Services"):
        st.info("AI Chatbots\nWhatsApp Automation\nAI Agents\nRecommendation Systems")

    if st.button("📂 Projects"):
        st.info("Movie Recommender System\nAI WhatsApp Bot\nAutomation Tools")

with col2:
    if st.button("💰 Pricing"):
        st.info("₹5,000 – ₹50,000+ depending on project")

    if st.button("📩 Hire Me"):
        st.info("Fill the form below 👇")

# --- FORM ---
st.divider()
st.subheader("📩 Work With Me")

name = st.text_input("Your Name")
email = st.text_input("Your Email")
project = st.text_area("Describe your project")

if st.button("Submit Request"):
    if name and email and project:
        try:
            sender = "webfreelancer19.2003@gmail.com"
            password = os.environ.get("EMAIL_PASSWORD")

            if not password:
                st.error("❌ EMAIL_PASSWORD not found. Restart VS Code.")
            else:
                # --- CREATE EMAIL ---
                msg = EmailMessage()
                msg['Subject'] = "New Lead 🚀"
                msg['From'] = sender
                msg['To'] = sender

                msg.set_content(f"""
Name: {name}
Email: {email}

Project Details:
{project}
""")

                # --- SEND EMAIL ---
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
                    smtp.login(sender, password)
                    smtp.send_message(msg)

                st.success("✅ Request sent successfully! I’ll contact you soon.")

        except Exception as e:
            st.error(f"❌ Error: {e}")
    else:
        st.error("❌ Please fill all fields")
        
# --- FOOTER ---
st.divider()
st.caption("© 2026 Saubhagya AI")


