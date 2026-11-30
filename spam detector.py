import streamlit as st

# Page configuration
st.set_page_config(page_title="Scam Message Detective", page_icon="🕵️", layout="centered")

# Title and Intro
st.title("🕵️ Scam Message Detective")
st.write("👋 Hey! Paste any suspicious message below, and let's check it together!")

# Spam clues dictionary
spam_clues = {
    "Personal Information": ["otp", "password", "pin"],
    "Money": ["send money", "receive money"],
    "Links": ["bit.ly", "tinyurl", "http://"],
    "Pressure": ["act now", "urgent", "click now", "account blocked"],
    "Prize": ["you won", "claim your prize", "free prize"]
}

# Text input area
user_input = st.text_area("Enter your suspicious text:", height=150, placeholder="Paste SMS, WhatsApp, or email text here...")

# Check button
if st.button("Scan Message 🔍", type="primary"):
    if not user_input.strip():
        st.warning("Please enter a message first before scanning!")
    else:
        suspicious_msg = user_input.lower()
        spam_counter = 0
        detected_details = []

        # Check every category and its keywords
        for category, clues in spam_clues.items():
            for clue in clues:
                if clue in suspicious_msg:
                    spam_counter += 1
                    detected_details.append(f"**{category}** (`{clue}`)")

        st.divider()
        st.subheader(f"Scan Results: {spam_counter} Spam Clue(s) Detected")

        # Display alert banners based on score
        if spam_counter >= 3:
            st.error("🚨 **HIGH ALERT: SPAM DETECTED!**\n\n❌ This message is packed with scam clues. Delete it immediately!")
        elif spam_counter > 0:
            st.warning("⚠️ **SUSPICIOUS: PROCEED WITH CAUTION**\n\n🧐 1 or 2 spam clues spotted. Don't panic, just ignore it and stay safe!")
        else:
            st.success("✅ **ALL CLEAR: CLEAN MESSAGE**\n\n🛡️ No danger detected! This message looks completely safe.")

        # Show which clues triggered the alert
        if detected_details:
            with st.expander("See Detected Clues"):
                for item in detected_details:
                    st.write(f"- {item}")