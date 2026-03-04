import sys
import os

# ── Make the Backend package importable ─────────────────────────────────────
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
from Backend.backend import generate_email

# ════════════════════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ════════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="AI Email Writer",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    /* Main header */
    .main-title {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #6b7280;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }
    /* Tone badge */
    .tone-formal   { color: #1e40af; background:#dbeafe; padding:3px 10px; border-radius:12px; font-weight:600; }
    .tone-friendly { color: #065f46; background:#d1fae5; padding:3px 10px; border-radius:12px; font-weight:600; }
    /* Email output box */
    .email-output {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-left: 4px solid #667eea;
        border-radius: 8px;
        padding: 1.4rem 1.6rem;
        font-family: 'Segoe UI', sans-serif;
        font-size: 0.95rem;
        line-height: 1.75;
        white-space: pre-wrap;
        color: #1e293b;
    }
    /* Section headers */
    .section-label {
        font-size: 0.85rem;
        font-weight: 600;
        color: #374151;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.3rem;
    }
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e1b4b 0%, #312e81 100%);
    }
    section[data-testid="stSidebar"] * {
        color: #e0e7ff !important;
    }
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stRadio label {
        color: #e0e7ff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ════════════════════════════════════════════════════════════════════════════
#  SIDEBAR  ── configuration panel
# ════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## ✉️ AI Email Writer")
    st.markdown("---")

    st.markdown("### 📋 Email Type")
    email_type = st.selectbox(
        label="Select type",
        options=["Professional", "Complaint", "Follow-Up"],
        label_visibility="collapsed",
    )

    st.markdown("### 🎨 Tone")
    tone = st.radio(
        label="Select tone",
        options=["Formal", "Friendly"],
        horizontal=True,
        label_visibility="collapsed",
    )

    st.markdown("---")

    if email_type == "Professional":
        icon, desc = "💼", "Write polished business emails for proposals, introductions, requests, and more."
    elif email_type == "Complaint":
        icon, desc = "📢", "Draft clear, assertive complaint emails that get results."
    else:
        icon, desc = "🔄", "Keep conversations moving with professional follow-up emails."

    st.info(f"**{icon} {email_type} Email**\n\n{desc}")

    st.markdown("---")
    st.caption("Powered by OpenAI + LangChain")


# ════════════════════════════════════════════════════════════════════════════
#  MAIN AREA
# ════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="main-title">✉️ AI Email Writer</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-title">Generate professional, complaint, and follow-up emails in seconds — with Formal or Friendly tone.</p>',
    unsafe_allow_html=True,
)

# ── Tone indicator ───────────────────────────────────────────────────────────
tone_class = "tone-formal" if tone == "Formal" else "tone-friendly"
tone_icon  = "🎩" if tone == "Formal" else "😊"
st.markdown(
    f'<span class="{tone_class}">{tone_icon} {tone} Tone · {email_type} Email</span>',
    unsafe_allow_html=True,
)
st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
#  DYNAMIC FORM
# ════════════════════════════════════════════════════════════════════════════
kwargs: dict = {}

# ── Professional Email ───────────────────────────────────────────────────────
if email_type == "Professional":
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<p class="section-label">Sender</p>', unsafe_allow_html=True)
        kwargs["sender_name"] = st.text_input("Your Name", placeholder="e.g. John Smith",   key="pro_sn")
        kwargs["sender_role"] = st.text_input("Your Role", placeholder="e.g. Sales Manager", key="pro_sr")
    with col2:
        st.markdown('<p class="section-label">Recipient</p>', unsafe_allow_html=True)
        kwargs["recipient_name"] = st.text_input("Recipient Name", placeholder="e.g. Jane Doe",        key="pro_rn")
        kwargs["recipient_role"] = st.text_input("Recipient Role", placeholder="e.g. Head of Procurement", key="pro_rr")

    st.markdown('<p class="section-label">Email Details</p>', unsafe_allow_html=True)
    kwargs["subject"] = st.text_input(
        "Subject / Purpose",
        placeholder="e.g. Partnership Proposal for Q2 2026",
        key="pro_sub",
    )
    kwargs["key_points"] = st.text_area(
        "Key Points to Cover",
        placeholder="• Introduce our new product line\n• Request a 30-minute demo call\n• Highlight mutual benefits",
        height=140,
        key="pro_kp",
    )

# ── Complaint Email ──────────────────────────────────────────────────────────
elif email_type == "Complaint":
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<p class="section-label">Your Details</p>', unsafe_allow_html=True)
        kwargs["sender_name"] = st.text_input("Your Name", placeholder="e.g. Emily Clark", key="com_sn")
        kwargs["incident_date"] = st.text_input(
            "Date of Incident",
            placeholder="e.g. February 28, 2026",
            key="com_date",
        )
    with col2:
        st.markdown('<p class="section-label">Recipient</p>', unsafe_allow_html=True)
        kwargs["recipient_name"]    = st.text_input("Contact Name",    placeholder="e.g. Customer Support Team", key="com_rn")
        kwargs["recipient_company"] = st.text_input("Company / Organisation", placeholder="e.g. TechCorp Ltd",  key="com_rc")

    st.markdown('<p class="section-label">Complaint Details</p>', unsafe_allow_html=True)
    kwargs["issue_description"] = st.text_area(
        "Describe the Issue",
        placeholder="e.g. I ordered a laptop on Feb 20 (order #45321). It arrived damaged with a cracked screen and a missing charger.",
        height=130,
        key="com_issue",
    )
    kwargs["desired_resolution"] = st.text_area(
        "Desired Resolution",
        placeholder="e.g. I request a full replacement or a complete refund within 7 business days.",
        height=100,
        key="com_res",
    )

# ── Follow-Up Email ──────────────────────────────────────────────────────────
elif email_type == "Follow-Up":
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<p class="section-label">Sender</p>', unsafe_allow_html=True)
        kwargs["sender_name"] = st.text_input("Your Name", placeholder="e.g. Michael Lee",  key="fu_sn")
        kwargs["sender_role"] = st.text_input("Your Role", placeholder="e.g. Project Lead", key="fu_sr")
    with col2:
        st.markdown('<p class="section-label">Recipient</p>', unsafe_allow_html=True)
        kwargs["recipient_name"] = st.text_input("Recipient Name", placeholder="e.g. Sarah Johnson", key="fu_rn")

    st.markdown('<p class="section-label">Follow-Up Details</p>', unsafe_allow_html=True)
    kwargs["original_context"] = st.text_area(
        "Original Context",
        placeholder="e.g. We met on March 1st at the Annual Tech Summit and discussed a potential collaboration on the AI dashboard project.",
        height=110,
        key="fu_ctx",
    )
    kwargs["follow_up_points"] = st.text_area(
        "Points to Follow Up On",
        placeholder="• Share the project timeline\n• Confirm budget approval\n• Discuss team allocation",
        height=110,
        key="fu_pts",
    )
    kwargs["next_steps"] = st.text_area(
        "Proposed Next Steps",
        placeholder="e.g. Schedule a 30-minute call next week to finalise the scope and sign the NDA.",
        height=90,
        key="fu_ns",
    )

# ════════════════════════════════════════════════════════════════════════════
#  GENERATE BUTTON
# ════════════════════════════════════════════════════════════════════════════
st.markdown("<br>", unsafe_allow_html=True)
generate_btn = st.button(
    f"⚡ Generate {email_type} Email",
    type="primary",
    use_container_width=True,
)

# ════════════════════════════════════════════════════════════════════════════
#  OUTPUT SECTION
# ════════════════════════════════════════════════════════════════════════════
if generate_btn:
    # ── Validate required fields ─────────────────────────────────────────────
    missing = [k for k, v in kwargs.items() if not str(v).strip()]
    if missing:
        labels = {
            # Professional
            "sender_name": "Your Name", "sender_role": "Your Role",
            "recipient_name": "Recipient Name", "recipient_role": "Recipient Role",
            "subject": "Subject / Purpose", "key_points": "Key Points",
            # Complaint
            "incident_date": "Date of Incident", "recipient_company": "Company",
            "issue_description": "Issue Description", "desired_resolution": "Desired Resolution",
            # Follow-Up
            "original_context": "Original Context",
            "follow_up_points": "Follow-Up Points", "next_steps": "Next Steps",
        }
        missing_labels = [labels.get(m, m) for m in missing]
        st.warning(f"⚠️ Please fill in: **{', '.join(missing_labels)}**")
    else:
        with st.spinner(f"✍️ Crafting your {tone.lower()} {email_type.lower()} email…"):
            try:
                email_output = generate_email(
                    email_type=email_type,
                    tone=tone,
                    **kwargs,
                )
                st.markdown("---")
                st.markdown("### 📧 Generated Email")

                # Copy-to-clipboard via download button
                col_out, col_copy = st.columns([5, 1])
                with col_out:
                    st.markdown(
                        f'<div class="email-output">{email_output}</div>',
                        unsafe_allow_html=True,
                    )
                with col_copy:
                    st.download_button(
                        label="⬇️ Download",
                        data=email_output,
                        file_name=f"{email_type.lower()}_email.txt",
                        mime="text/plain",
                        use_container_width=True,
                    )

                # Stats row
                word_count = len(email_output.split())
                char_count = len(email_output)
                st.caption(f"📊 {word_count} words · {char_count} characters")

            except Exception as e:
                st.error(f"❌ Generation failed: {e}")
                st.info("Please check that your **OPENAI_API_KEY** is set correctly in `keys/.env`.")

# ── Empty state ──────────────────────────────────────────────────────────────
else:
    st.markdown("---")
    st.markdown(
        """
        <div style="text-align:center; color:#94a3b8; padding:2rem 0;">
            <div style="font-size:3rem;">✉️</div>
            <p style="font-size:1.1rem; margin-top:0.5rem;">
                Fill in the form above and click <strong>Generate</strong> to create your email.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
