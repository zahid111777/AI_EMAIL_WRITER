import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# ── Load API key ────────────────────────────────────────────────────────────
# Resolve absolute path so it works regardless of cwd (e.g. when run via Streamlit)
_BASE_DIR = Path(__file__).resolve().parent.parent   # repo root
env_path  = _BASE_DIR / "keys" / ".env"
load_dotenv(dotenv_path=env_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise EnvironmentError(
        f"OPENAI_API_KEY not found. Looked for .env at: {env_path}\n"
        "Make sure the file exists and contains: OPENAI_API_KEY=sk-..."
    )


# ── LLM initializer ─────────────────────────────────────────────────────────
def get_llm(model: str = "gpt-3.5-turbo", temperature: float = 0.7) -> ChatOpenAI:
    """Return a ChatOpenAI instance."""
    return ChatOpenAI(
        model=model,
        temperature=temperature,
        openai_api_key=OPENAI_API_KEY,
    )


# ════════════════════════════════════════════════════════════════════════════
#  PROMPT TEMPLATES
# ════════════════════════════════════════════════════════════════════════════

PROFESSIONAL_EMAIL_TEMPLATE = PromptTemplate(
    input_variables=[
        "sender_name", "sender_role",
        "recipient_name", "recipient_role",
        "subject", "key_points", "tone",
    ],
    template="""You are an expert business communication writer.

Write a {tone} professional email with the following details:

- Sender: {sender_name} ({sender_role})
- Recipient: {recipient_name} ({recipient_role})
- Subject: {subject}
- Key Points to Cover:
{key_points}

Guidelines:
- Tone: {tone} (formal = polished & structured | friendly = warm & approachable)
- Include a clear subject line at the top (Subject: ...)
- Open with an appropriate greeting
- Address all key points clearly and concisely
- Close professionally with the sender's name

Write the complete email now:""",
)

COMPLAINT_EMAIL_TEMPLATE = PromptTemplate(
    input_variables=[
        "sender_name",
        "recipient_name", "recipient_company",
        "issue_description", "incident_date",
        "desired_resolution", "tone",
    ],
    template="""You are an expert at writing assertive yet professional complaint letters.

Write a {tone} complaint email with the following details:

- Sender: {sender_name}
- Recipient: {recipient_name} at {recipient_company}
- Date of Incident: {incident_date}
- Issue Description:
{issue_description}
- Desired Resolution:
{desired_resolution}

Guidelines:
- Tone: {tone} (formal = strictly professional & assertive | friendly = firm but polite)
- Include a clear subject line at the top (Subject: ...)
- State the complaint clearly without being aggressive
- Reference the date/context of the incident
- Clearly state what resolution you expect
- Close with the sender's name

Write the complete complaint email now:""",
)

FOLLOW_UP_EMAIL_TEMPLATE = PromptTemplate(
    input_variables=[
        "sender_name", "sender_role",
        "recipient_name",
        "original_context",
        "follow_up_points",
        "next_steps", "tone",
    ],
    template="""You are an expert at writing concise and effective follow-up emails.

Write a {tone} follow-up email with the following details:

- Sender: {sender_name} ({sender_role})
- Recipient: {recipient_name}
- Original Context (meeting / conversation / email):
{original_context}
- Points to Follow Up On:
{follow_up_points}
- Proposed Next Steps:
{next_steps}

Guidelines:
- Tone: {tone} (formal = concise & professional | friendly = conversational & engaging)
- Include a clear subject line at the top (Subject: ...)
- Briefly reference the original interaction
- Follow up on each listed point clearly
- Suggest or confirm concrete next steps
- Close with the sender's name

Write the complete follow-up email now:""",
)


# ════════════════════════════════════════════════════════════════════════════
#  EMAIL GENERATION FUNCTIONS
# ════════════════════════════════════════════════════════════════════════════

def generate_professional_email(
    sender_name: str,
    sender_role: str,
    recipient_name: str,
    recipient_role: str,
    subject: str,
    key_points: str,
    tone: str = "formal",
) -> str:
    """Generate a professional business email."""
    llm = get_llm()
    chain = PROFESSIONAL_EMAIL_TEMPLATE | llm
    result = chain.invoke({
        "sender_name": sender_name,
        "sender_role": sender_role,
        "recipient_name": recipient_name,
        "recipient_role": recipient_role,
        "subject": subject,
        "key_points": key_points,
        "tone": tone,
    })
    return result.content.strip()


def generate_complaint_email(
    sender_name: str,
    recipient_name: str,
    recipient_company: str,
    issue_description: str,
    incident_date: str,
    desired_resolution: str,
    tone: str = "formal",
) -> str:
    """Generate a complaint email."""
    llm = get_llm()
    chain = COMPLAINT_EMAIL_TEMPLATE | llm
    result = chain.invoke({
        "sender_name": sender_name,
        "recipient_name": recipient_name,
        "recipient_company": recipient_company,
        "issue_description": issue_description,
        "incident_date": incident_date,
        "desired_resolution": desired_resolution,
        "tone": tone,
    })
    return result.content.strip()


def generate_followup_email(
    sender_name: str,
    sender_role: str,
    recipient_name: str,
    original_context: str,
    follow_up_points: str,
    next_steps: str,
    tone: str = "formal",
) -> str:
    """Generate a follow-up email."""
    llm = get_llm()
    chain = FOLLOW_UP_EMAIL_TEMPLATE | llm
    result = chain.invoke({
        "sender_name": sender_name,
        "sender_role": sender_role,
        "recipient_name": recipient_name,
        "original_context": original_context,
        "follow_up_points": follow_up_points,
        "next_steps": next_steps,
        "tone": tone,
    })
    return result.content.strip()


# ════════════════════════════════════════════════════════════════════════════
#  DISPATCHER  (called by frontend)
# ════════════════════════════════════════════════════════════════════════════

def generate_email(email_type: str, tone: str, **kwargs) -> str:
    """
    Central dispatcher.

    Parameters
    ----------
    email_type : str
        One of: 'Professional', 'Complaint', 'Follow-Up'
    tone : str
        'Formal' or 'Friendly'
    **kwargs :
        All required fields for the chosen email type.

    Returns
    -------
    str
        The generated email text.
    """
    tone_lower = tone.lower()

    if email_type == "Professional":
        return generate_professional_email(
            sender_name=kwargs["sender_name"],
            sender_role=kwargs["sender_role"],
            recipient_name=kwargs["recipient_name"],
            recipient_role=kwargs["recipient_role"],
            subject=kwargs["subject"],
            key_points=kwargs["key_points"],
            tone=tone_lower,
        )
    elif email_type == "Complaint":
        return generate_complaint_email(
            sender_name=kwargs["sender_name"],
            recipient_name=kwargs["recipient_name"],
            recipient_company=kwargs["recipient_company"],
            issue_description=kwargs["issue_description"],
            incident_date=kwargs["incident_date"],
            desired_resolution=kwargs["desired_resolution"],
            tone=tone_lower,
        )
    elif email_type == "Follow-Up":
        return generate_followup_email(
            sender_name=kwargs["sender_name"],
            sender_role=kwargs["sender_role"],
            recipient_name=kwargs["recipient_name"],
            original_context=kwargs["original_context"],
            follow_up_points=kwargs["follow_up_points"],
            next_steps=kwargs["next_steps"],
            tone=tone_lower,
        )
    else:
        raise ValueError(f"Unknown email_type: '{email_type}'. "
                         "Choose from: Professional, Complaint, Follow-Up")
