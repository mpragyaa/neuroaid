import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from retriever import query_rag
from datetime import datetime

st.set_page_config(
    page_title="NeuroAid",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

div[data-testid="stHeader"] { display: none !important; }
div[data-testid="stToolbar"] { display: none !important; }

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background-color: #ffffff !important;
}

.main .block-container {
    padding-top: 1rem !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
    max-width: 100% !important;
}

.blob-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    z-index: 0;
    pointer-events: none;
}

.blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(70px);
    opacity: 0.45;
    animation: blobMove 8s ease-in-out infinite alternate;
}

.blob1 { width: 520px; height: 520px; background: radial-gradient(circle, #c4b5fd, #a78bfa); top: -120px; right: -120px; animation-duration: 9s; }
.blob2 { width: 420px; height: 420px; background: radial-gradient(circle, #ddd6fe, #c4b5fd); bottom: -120px; left: -100px; animation-duration: 11s; animation-delay: -3s; }
.blob3 { width: 320px; height: 320px; background: radial-gradient(circle, #ede9fe, #c4b5fd); top: 40%; left: 35%; animation-duration: 13s; animation-delay: -6s; }
.blob4 { width: 200px; height: 200px; background: radial-gradient(circle, #f3e8ff, #ddd6fe); top: 10%; right: 25%; animation-duration: 10s; animation-delay: -2s; }
.blob5 { width: 600px; height: 600px; background: radial-gradient(circle, #ede9fe, #c4b5fd); bottom: -200px; right: 10%; animation-duration: 14s; animation-delay: -5s; }
.blob6 { width: 150px; height: 150px; background: radial-gradient(circle, #ddd6fe, #a78bfa); top: 65%; left: 8%; animation-duration: 8s; animation-delay: -1s; }
.blob7 { width: 380px; height: 380px; background: radial-gradient(circle, #e9d5ff, #c4b5fd); top: 5%; left: -100px; animation-duration: 12s; animation-delay: -4s; }

@keyframes blobMove {
    0%   { transform: translate(0px, 0px) scale(1); }
    33%  { transform: translate(30px, -50px) scale(1.05); }
    66%  { transform: translate(-20px, 20px) scale(0.95); }
    100% { transform: translate(10px, -30px) scale(1.02); }
}
/* SIDEBAR */

[data-testid="stSidebar"]{
    background:#534AB7 !important;
}

[data-testid="stSidebar"] > div{
    background:#534AB7 !important;
}

[data-testid="stSidebarContent"]{
    background:#534AB7 !important;
}

[data-testid="stSidebar"] *{
    color:white !important;
}

/* Sidebar buttons */
/* ===========================
   SIDEBAR (Streamlit 1.58)
   =========================== */

/* Entire sidebar */
section[data-testid="stSidebar"]{
    background:#534AB7 !important;
}

section[data-testid="stSidebar"] > div{
    background:#534AB7 !important;
}

div[data-testid="stSidebarContent"]{
    background:#534AB7 !important;
}

/* Force every nested container */
section[data-testid="stSidebar"] *{
    color:white !important;
}

/* Remove default transparent layers */
section[data-testid="stSidebar"] .block-container{
    background:transparent !important;
}

/* ===========================
   SIDEBAR BUTTONS
   =========================== */

section[data-testid="stSidebar"] .stButton > button{
    width:100% !important;
    background:rgba(255,255,255,0.08) !important;
    color:#ffffff !important;
    border:1px solid rgba(255,255,255,0.15) !important;
    border-radius:12px !important;
    padding:10px 14px !important;
    text-align:left !important;
    box-shadow:none !important;
}

section[data-testid="stSidebar"] .stButton > button:hover{
    background:rgba(255,255,255,0.18) !important;
    border-color:rgba(255,255,255,0.25) !important;
    color:white !important;
}

section[data-testid="stSidebar"] .stButton > button *{
    color:white !important;
}

/* ===========================
   ROLE BADGE
   =========================== */

.role-badge{
    background:rgba(255,255,255,.12);
    border:1px solid rgba(255,255,255,.18);
    border-radius:10px;
    padding:10px 14px;
    font-size:12px;
    color:white !important;
    margin-bottom:16px;
}

/* ===========================
   NAV LABELS
   =========================== */

.nav-label{
    font-size:10px;
    opacity:.55;
    letter-spacing:1px;
    text-transform:uppercase;
    margin:14px 0 6px;
    color:white !important;
}

.landing-wrap {
    max-width: 860px;
    margin: 0 auto;
    padding: 8px 0 40px;
    position: relative;
    z-index: 1;
}

.landing-hero {
    text-align: center;
    padding: 32px 20px 24px;
    background: rgba(255,255,255,0.9);
    border-radius: 20px;
    margin-bottom: 20px;
    border: 0.5px solid #e0deff;
    box-shadow: 0 4px 24px rgba(139,92,246,0.08);
}

.landing-title { font-size: 38px; font-weight: 700; color: #534AB7; letter-spacing: -1px; margin-bottom: 4px; }
.landing-sub { font-size: 13px; font-weight: 600; color: #1D9E75; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 10px; }
.landing-desc { font-size: 14px; color: #666; line-height: 1.7; max-width: 480px; margin: 0 auto; }

.section-title { font-size: 18px; font-weight: 700; color: #1a1a1a; margin: 24px 0 14px; position: relative; z-index: 1; }

.mgmt-card {
    background: rgba(255,255,255,0.9);
    border: 0.5px solid #e0deff;
    border-radius: 16px;
    padding: 18px 20px;
    margin-bottom: 12px;
    display: flex;
    gap: 14px;
    align-items: flex-start;
    box-shadow: 0 2px 8px rgba(139,92,246,0.04);
}

.mgmt-icon { width: 40px; height: 40px; border-radius: 12px; background: #EEEDFE; display: flex; align-items: center; justify-content: center; font-size: 18px; flex-shrink: 0; }
.mgmt-title { font-size: 14px; font-weight: 600; color: #1a1a1a; margin-bottom: 4px; }
.mgmt-desc { font-size: 12px; color: #888; line-height: 1.5; }

.cta-box {
    background: linear-gradient(135deg, #534AB7 0%, #7C3AED 100%);
    border-radius: 20px;
    padding: 32px 24px;
    text-align: center;
    margin-top: 24px;
}
.cta-title { font-size: 22px; font-weight: 700; color: white; margin-bottom: 8px; }
.cta-desc { font-size: 13px; color: rgba(255,255,255,0.8); margin-bottom: 20px; }

.disclaimer {
    background: #EEEDFE;
    border: 0.5px solid #CECBF6;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 12px;
    color: #534AB7;
    margin-bottom: 14px;
    position: relative;
    z-index: 1;
}

.source-box {
    background: #E1F5EE;
    border-left: 3px solid #1D9E75;
    border-radius: 4px;
    padding: 6px 10px;
    font-size: 11px;
    color: #0F6E56;
    margin-top: 8px;
}

.tip-card {
    background: rgba(255,255,255,0.9);
    border: 0.5px solid #e0deff;
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 10px;
}
.tip-title { font-size: 13px; font-weight: 600; color: #534AB7; margin-bottom: 4px; }
.tip-body { font-size: 12px; color: #666; line-height: 1.6; }

.chat-hero { text-align: center; padding: 40px 20px 28px; position: relative; z-index: 1; }
.sparkle-icon { font-size: 52px; margin-bottom: 16px; display: block; animation: float 3s ease-in-out infinite; }
@keyframes float { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-10px); } }
.chat-hero-title { font-size: 28px; font-weight: 700; color: #1a1a1a; margin-bottom: 4px; }
.chat-hero-sub { font-size: 24px; font-weight: 700; color: #534AB7; margin-bottom: 12px; }
.chat-hero-desc { font-size: 13px; color: #888; line-height: 1.6; max-width: 400px; margin: 0 auto 20px; }

.stChatMessage[data-testid="stChatMessageUser"] {
    background: #534AB7 !important;
    border: none !important;
    margin-left: auto !important;
    max-width: 75% !important;
}
.stChatMessage[data-testid="stChatMessageUser"] p { color: white !important; }
.stChatMessage[data-testid="stChatMessageUser"] * { color: white !important; }
.stChatMessage[data-testid="stChatMessageAssistant"] {
    background: rgba(245,243,255,0.95) !important;
    border: 1px solid #e0deff !important;
    max-width: 75% !important;
}
.stChatMessage[data-testid="stChatMessageAssistant"] p { color: #1a1a1a !important; }
.stChatMessage * { color: #1a1a1a !important; }
[data-testid="stChatMessageContent"] p { color: #1a1a1a !important; }

.stChatInput > div {
    background: white !important;
    border: 1px solid #e0deff !important;
    border-radius: 24px !important;
}

.stTextInput > div > div > input {
    border-radius: 10px !important;
    border: 1px solid #e0deff !important;
    padding: 10px 14px !important;
    font-size: 14px !important;
    color: #1a1a1a !important;
    background: #F8F7FF !important;
}
.stTextInput > label { color: #555 !important; font-size: 13px !important; font-weight: 500 !important; }

.main div.stButton > button {
    background: white !important;
    background-color: white !important;
    border: 1px solid #e0deff !important;
    border-radius: 16px !important;
    padding: 16px !important;
    text-align: center !important;
    white-space: pre-wrap !important;
    height: auto !important;
    color: #1a1a1a !important;
    box-shadow: 0 2px 8px rgba(139,92,246,0.06) !important;
}
.main div.stButton > button:hover {
    border-color: #534AB7 !important;
    color: #534AB7 !important;
    background: #f5f3ff !important;
}
.main div.stButton > button p,
.main div.stButton > button span,
.main div.stButton > button div {
    color: #1a1a1a !important;
}

.login-card {
    background: rgba(255,255,255,0.95);
    border-radius: 20px;
    padding: 40px 36px;
    border: 0.5px solid #e0deff;
    text-align: center;
    box-shadow: 0 4px 24px rgba(139,92,246,0.08);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="blob-container">
    <div class="blob blob1"></div>
    <div class="blob blob2"></div>
    <div class="blob blob3"></div>
    <div class="blob blob4"></div>
    <div class="blob blob5"></div>
    <div class="blob blob6"></div>
    <div class="blob blob7"></div>
</div>
""", unsafe_allow_html=True)

# ── SESSION STATE ──
for key, val in [("messages", []), ("role", None), ("page", "home"),
                 ("hindi", False), ("logged_in", False), ("user_email", "")]:
    if key not in st.session_state:
        st.session_state[key] = val

# persist login across reloads
if not st.session_state.logged_in and "user" in st.query_params:
    st.session_state.logged_in = True
    st.session_state.user_email = st.query_params["user"]
    st.session_state.page = "role_select"

PAGES = {
    "General chat": "💬",
    "Newly diagnosed": "🧠",
    "Doctor visit prep": "🩺",
    "Caregiver support": "❤️",
    "Nutrition & lifestyle": "🥗",
    "Clinical trials": "🔬",
    "Exercise & Mobility": "🏃",
    "Emotional Wellbeing": "🧘",
    "Latest Research": "📰",
}

PAGE_PROMPTS = {
    "General chat": "",
    "Newly diagnosed": "The user was just diagnosed with Parkinson's and is overwhelmed. Walk them through what this means in a calm, staged, hopeful way. ",
    "Doctor visit prep": "Help the user prepare for their neurologist appointment. Format as a numbered list of questions. ",
    "Caregiver support": "The user is a caregiver. Be warm, empathetic and practical. Acknowledge how hard caregiving is. ",
    "Nutrition & lifestyle": "Answer about diet, exercise, sleep for Parkinson's. Be specific and practical. ",
    "Clinical trials": "Help the user understand clinical trials for Parkinson's. ",
    "Exercise & Mobility": "Give guided exercise and mobility advice tailored for Parkinson's patients. Focus on balance, coordination and safe movement. ",
    "Emotional Wellbeing": "The user wants emotional support. Offer calming, grounding suggestions and acknowledge the emotional weight of living with or caring for someone with Parkinson's. ",
    "Latest Research": "Share recent, credible research developments and trends in Parkinson's treatment based on the provided context. ",
}

WELCOME_MESSAGES = {
    "General chat": "Hi! I'm NeuroAid 🧠 Ask me anything about Parkinson's disease — symptoms, medications, caregiving, or anything else on your mind.",
    "Newly diagnosed": "I know a new diagnosis can feel overwhelming. You're not alone — let's take it one step at a time.",
    "Doctor visit prep": "Let's prepare for your neurologist visit. Tell me your symptoms or concerns and I'll help you build the right questions.",
    "Caregiver support": "Caregiving is one of the hardest and most loving things a person can do. I'm here for you — what's on your mind?",
    "Nutrition & lifestyle": "Diet, exercise, and sleep can make a real difference. What would you like to explore?",
    "Clinical trials": "Clinical trials can offer access to new treatments. Where would you like to start?",
    "Exercise & Mobility": "Movement matters a lot in Parkinson's care. Want guided exercises for balance, gait, or general mobility?",
    "Emotional Wellbeing": "It's okay to not be okay sometimes. I'm here to help you find some calm — what's been on your mind?",
    "Latest Research": "Curious about the latest in Parkinson's research? Ask me about new treatments, trials, or breakthroughs.",
}

SUGGESTED_QUESTIONS = {
    "General chat": ["What are early symptoms?", "How does PD progress?", "What is levodopa?", "Can PD be cured?"],
    "Newly diagnosed": ["What does this diagnosis mean?", "What should I do first?", "Will it get worse?", "How do I tell my family?"],
    "Doctor visit prep": ["I have tremors in the morning", "My balance is getting worse", "I'm not sleeping well", "I want to review my medications"],
    "Caregiver support": ["I feel burnt out", "How do I help with freezing?", "How do I talk to them about PD?", "I need time for myself"],
    "Nutrition & lifestyle": ["What foods help PD?", "Is exercise important?", "How does sleep affect symptoms?", "Should I avoid anything?"],
    "Clinical trials": ["What trials are available?", "How do I qualify?", "Are trials safe?", "What questions should I ask?"],
    "Exercise & Mobility": ["Exercises for balance?", "How to prevent freezing?", "Safe stretches for stiffness?", "How often should I exercise?"],
    "Emotional Wellbeing": ["I feel anxious about the future", "How do I manage stress?", "I feel isolated", "Tips for staying positive"],
    "Latest Research": ["Any new treatments?", "What about stem cell research?", "Latest on deep brain stimulation?", "Promising clinical trials?"],
}

PAGE_TIPS = {
    "General chat": [("💡 Did you know?", "Parkinson's affects 10 million people worldwide. You are not alone."), ("🔬 Research backed", "Answers grounded in peer-reviewed PubMed papers.")],
    "Newly diagnosed": [("🌱 Take it slow", "Focus on one question at a time — there's no rush."), ("👨‍⚕️ Your team matters", "A good neurologist relationship makes a huge difference.")],
    "Doctor visit prep": [("📋 Be specific", "Note when, how often, and how severe your symptoms are."), ("🎙️ Speak up", "Write your top 3 concerns before the visit.")],
    "Caregiver support": [("❤️ You matter too", "Caregiver burnout is real. Self-care isn't selfish."), ("🤝 Ask for help", "Support groups and respite care exist for caregivers.")],
    "Nutrition & lifestyle": [("🥦 Protein timing", "Taking levodopa with protein can reduce its effect."), ("🚶 Move daily", "Gentle walking has been shown to slow PD progression.")],
    "Clinical trials": [("🔬 Trials = hope", "Participation helps future patients too."), ("🛡️ Safety first", "All trials go through ethics review. You can withdraw anytime.")],
    "Exercise & Mobility": [("🏃 Stay consistent", "Even 10 minutes daily helps more than one long session weekly."), ("⚖️ Balance focus", "Balance exercises reduce fall risk significantly.")],
    "Emotional Wellbeing": [("🧘 You're not alone", "Anxiety and mood changes are common with PD."), ("💬 Talk it out", "Support groups can help more than people expect.")],
    "Latest Research": [("📰 Stay informed", "Research into PD is moving fast — new trials open regularly."), ("🔬 Always verify", "Check with your neurologist before acting on new research.")],
}

hour = datetime.now().hour
greeting = "Good Morning" if hour < 12 else "Good Afternoon" if hour < 17 else "Good Evening"

# ── SUPABASE HELPERS ──
def get_supabase():
    from supabase import create_client
    from dotenv import load_dotenv
    load_dotenv()
    return create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

def save_symptom_log(user_email, mood, tremor, stiffness, notes):
    try:
        sb = get_supabase()
        sb.table("symptom_logs").insert({
            "user_email": user_email,
            "log_date": datetime.now().strftime("%Y-%m-%d"),
            "mood": mood,
            "tremor_level": tremor,
            "stiffness_level": stiffness,
            "notes": notes,
        }).execute()
        return True
    except Exception as e:
        st.error(f"Couldn't save log: {str(e)}")
        return False

def get_symptom_logs(user_email):
    try:
        sb = get_supabase()
        res = sb.table("symptom_logs").select("*").eq("user_email", user_email).order("created_at", desc=True).limit(10).execute()
        return res.data
    except Exception:
        return []

def save_medication(user_email, med_name, dosage, time_of_day):
    try:
        sb = get_supabase()
        sb.table("medications").insert({
            "user_email": user_email,
            "med_name": med_name,
            "dosage": dosage,
            "time_of_day": time_of_day,
        }).execute()
        return True
    except Exception as e:
        st.error(f"Couldn't save medication: {str(e)}")
        return False

def get_medications(user_email):
    try:
        sb = get_supabase()
        res = sb.table("medications").select("*").eq("user_email", user_email).order("created_at", desc=True).execute()
        return res.data
    except Exception:
        return []

def delete_medication(med_id):
    try:
        sb = get_supabase()
        sb.table("medications").delete().eq("id", med_id).execute()
        return True
    except Exception:
        return False

# ── SIDEBAR ──
def sidebar():
    with st.sidebar:
        st.markdown("## 🧠 NeuroAid")
        st.markdown(f'<div class="role-badge">● {st.session_state.role} mode</div>', unsafe_allow_html=True)
        st.markdown('<div class="nav-label">Main</div>', unsafe_allow_html=True)
        if st.button("🏠 Home", key="nav_home"):
            st.session_state.page = "home"
            st.session_state.messages = []
            st.rerun()
        for page in ["General chat", "Newly diagnosed", "Doctor visit prep"]:
            if st.button(f"{PAGES[page]} {page}", key=f"nav_{page}"):
                st.session_state.page = page
                st.session_state.messages = []
                st.rerun()
        st.markdown('<div class="nav-label">Support</div>', unsafe_allow_html=True)
        support_pages = ["Caregiver support", "Nutrition & lifestyle", "Clinical trials", "Exercise & Mobility", "Emotional Wellbeing", "Latest Research"]
        if st.session_state.role == "Patient":
            support_pages = ["Nutrition & lifestyle", "Clinical trials", "Exercise & Mobility", "Emotional Wellbeing", "Latest Research"]
        for page in support_pages:
            if st.button(f"{PAGES[page]} {page}", key=f"nav_{page}"):
                st.session_state.page = page
                st.session_state.messages = []
                st.rerun()
        st.markdown('<div class="nav-label">Tools</div>', unsafe_allow_html=True)
        if st.button("📋 Symptom Tracker", key="nav_tracker"):
            st.session_state.page = "tracker"
            st.rerun()
        if st.button("💊 Medications", key="nav_meds"):
            st.session_state.page = "medications"
            st.rerun()
        st.markdown("---")
        hindi = st.toggle("🇮🇳 हिंदी mode", value=st.session_state.hindi)
        if hindi != st.session_state.hindi:
            st.session_state.hindi = hindi
            st.session_state.messages = []
            st.rerun()
        st.markdown("---")
        if st.button("🔄 Switch role"):
            st.session_state.role = None
            st.session_state.messages = []
            st.rerun()
        if st.button("🚪 Logout"):
            for key in ["logged_in", "role", "messages", "page", "user_email"]:
                st.session_state[key] = False if key == "logged_in" else [] if key == "messages" else None if key in ["role", "user_email"] else "home"
            st.query_params.clear()
            st.rerun()
        st.markdown('<p style="font-size:10px;opacity:0.5;margin-top:16px;line-height:1.6;">Not a substitute for medical advice. Always consult your neurologist.</p>', unsafe_allow_html=True)

# ── LOGIN ──
if not st.session_state.logged_in:
    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        st.markdown("""
        <div class="login-card">
            <div style="font-size:48px;margin-bottom:8px;">🧠</div>
            <div style="font-size:28px;font-weight:700;color:#534AB7;margin-bottom:4px;">NeuroAid</div>
            <div style="font-size:13px;color:#1D9E75;font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:6px;">Your AI companion for Parkinson's</div>
            <div style="font-size:13px;color:#888;margin-bottom:28px;">Grounded in research. Built with compassion.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        email = st.text_input("Email address", placeholder="you@example.com")
        password = st.text_input("Password", type="password", placeholder="••••••••")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Sign In", use_container_width=True):
                if email and password:
                    try:
                        from supabase import create_client
                        from dotenv import load_dotenv
                        load_dotenv()
                        supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
                        supabase.auth.sign_in_with_password({"email": email, "password": password})
                        st.session_state.logged_in = True
                        st.session_state.user_email = email
                        st.session_state.page = "role_select"
                        st.query_params["user"] = email
                        st.rerun()
                    except Exception:
                        st.error("Invalid email or password.")
                else:
                    st.warning("Please enter your email and password.")
        with col2:
            if st.button("Sign Up", use_container_width=True):
                if email and password:
                    try:
                        from supabase import create_client
                        from dotenv import load_dotenv
                        load_dotenv()
                        supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
                        supabase.auth.sign_up({"email": email, "password": password})
                        st.success("Account created! Check your email to confirm, then sign in.")
                    except Exception as e:
                        st.error(f"Sign up failed: {str(e)}")
                else:
                    st.warning("Please enter your email and password.")
        st.markdown("<p style='font-size:11px;color:#bbb;text-align:center;margin-top:16px;'>⚠️ General information only. Always consult your neurologist.</p>", unsafe_allow_html=True)

# ── ROLE SELECTION ──
elif st.session_state.role is None:
    _, col, _ = st.columns([1, 1.5, 1])
    with col:
        st.markdown("""
        <div style="text-align:center;padding:32px 0 20px;">
            <div style="font-size:48px;margin-bottom:10px;">🧠</div>
            <div style="font-size:32px;font-weight:700;color:#534AB7;margin-bottom:6px;">Welcome to NeuroAid</div>
            <div style="font-size:14px;color:#888;margin-bottom:28px;">How would you like to use NeuroAid today?</div>
        </div>
        """, unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("""
            <div style="background:white;border:1.5px solid #e0deff;border-radius:16px;padding:24px 20px;text-align:center;margin-bottom:12px;">
                <div style="font-size:36px;margin-bottom:10px;">🙋</div>
                <div style="font-size:15px;font-weight:600;color:#1a1a1a;margin-bottom:6px;">I am a Patient</div>
                <div style="font-size:12px;color:#999;line-height:1.5;">Get clear answers about your diagnosis, symptoms, and treatment options</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Continue as Patient →", use_container_width=True, key="patient_btn"):
                st.session_state.role = "Patient"
                st.session_state.page = "home"
                st.rerun()
        with col_b:
            st.markdown("""
            <div style="background:white;border:1.5px solid #e0deff;border-radius:16px;padding:24px 20px;text-align:center;margin-bottom:12px;">
                <div style="font-size:36px;margin-bottom:10px;">❤️</div>
                <div style="font-size:15px;font-weight:600;color:#1a1a1a;margin-bottom:6px;">I am a Caregiver</div>
                <div style="font-size:12px;color:#999;line-height:1.5;">Find practical guidance and emotional support for caring for your loved one</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Continue as Caregiver →", use_container_width=True, key="caregiver_btn"):
                st.session_state.role = "Caregiver"
                st.session_state.page = "home"
                st.rerun()

# ── HOME PAGE ──
elif st.session_state.page == "home":
    sidebar()
    st.markdown('<div class="landing-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="landing-hero">
        <div style="font-size:48px;margin-bottom:8px;">🧠</div>
        <div class="landing-title">NeuroAid</div>
        <div class="landing-sub">Your AI companion for Parkinson's support</div>
        <div class="landing-desc" style="margin-top:8px;">Grounded in research. Built with compassion. Supporting patients and caregivers every step of the journey.</div>
    </div>
    """, unsafe_allow_html=True)

    # clickable feature cards
    feature_pages = ["General chat", "Newly diagnosed", "Doctor visit prep", "Caregiver support", "Nutrition & lifestyle", "Clinical trials"]
    feature_descs = {
        "General chat": "Ask anything about symptoms or daily care",
        "Newly diagnosed": "Gentle guide through your first steps",
        "Doctor visit prep": "Build the right questions for your neurologist",
        "Caregiver support": "Support for the people who give support",
        "Nutrition & lifestyle": "Diet and lifestyle for better living",
        "Clinical trials": "Explore treatment research opportunities",
    }
    if st.session_state.role == "Patient":
        feature_pages = [p for p in feature_pages if p != "Caregiver support"]

    cols = st.columns(3)
    for i, page in enumerate(feature_pages):
        with cols[i % 3]:
            if st.button(f"{PAGES[page]}\n\n**{page}**\n\n{feature_descs[page]}", key=f"feat_{page}", use_container_width=True):
                st.session_state.page = page
                st.session_state.messages = []
                st.rerun()

    st.markdown('<div class="section-title">Management Tools</div>', unsafe_allow_html=True)

    mgmt_items = [
        ("📋", "Daily Symptom Tracking", "Log tremors, mood, and stiffness. Share trends with your clinical team during visits.", "tracker"),
        ("💊", "Medication Reminders", "Track your medication schedule and never miss a dose.", "medications"),
        ("🏃", "Exercise & Mobility", "Guided movements to improve balance and coordination for Parkinson's patients.", "Exercise & Mobility"),
        ("🧘", "Emotional Wellbeing", "Calming tools to manage the anxiety and mood shifts often associated with PD.", "Emotional Wellbeing"),
        ("📰", "Latest Research", "Curated updates on new treatments, trials, and scientific breakthroughs.", "Latest Research"),
    ]

    for icon, title, desc, target_page in mgmt_items:
        if st.button(f"{icon}   **{title}**\n\n{desc}", key=f"mgmt_{target_page}", use_container_width=True):
            st.session_state.page = target_page
            if target_page not in ["tracker", "medications"]:
                st.session_state.messages = []
            st.rerun()

    st.markdown("""
    <div class="cta-box">
        <div class="cta-title">Ready to start? ✨</div>
        <div class="cta-desc">Our AI companion is ready to listen and help whenever you need support.</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("✨ Start Chatting →", key="start_chat"):
        st.session_state.page = "General chat"
        st.session_state.messages = []
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ── SYMPTOM TRACKER ──
elif st.session_state.page == "tracker":
    sidebar()
    st.markdown('<div class="landing-wrap">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📋 Daily Symptom Tracking</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#888;font-size:13px;margin-bottom:20px;position:relative;z-index:1;">Log how you\'re feeling today. Your entries are saved and can be shared with your clinical team.</p>', unsafe_allow_html=True)
    with st.form("symptom_form"):
        mood = st.selectbox("Mood today", ["😊 Great", "🙂 Good", "😐 Okay", "😔 Low", "😣 Difficult"])
        tremor = st.slider("Tremor level", 0, 10, 0, help="0 = none, 10 = severe")
        stiffness = st.slider("Stiffness level", 0, 10, 0, help="0 = none, 10 = severe")
        notes = st.text_area("Notes (optional)", placeholder="Anything else you noticed today...")
        submitted = st.form_submit_button("Save log")
        if submitted:
            if save_symptom_log(st.session_state.user_email, mood, tremor, stiffness, notes):
                st.success("Logged! Great job staying on top of this.")
                st.rerun()
    st.markdown('<div class="section-title">Recent logs</div>', unsafe_allow_html=True)
    logs = get_symptom_logs(st.session_state.user_email)
    if logs:
        for log in logs:
            st.markdown(f"""
            <div class="tip-card">
                <div class="tip-title">{log.get('log_date', '')} — {log.get('mood', '')}</div>
                <div class="tip-body">Tremor: {log.get('tremor_level', 0)}/10 &nbsp;•&nbsp; Stiffness: {log.get('stiffness_level', 0)}/10
                {f"<br>{log.get('notes')}" if log.get('notes') else ""}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<p style="color:#aaa;font-size:13px;">No logs yet — start tracking above!</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── MEDICATIONS ──
elif st.session_state.page == "medications":
    sidebar()
    st.markdown('<div class="landing-wrap">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">💊 Medication Reminders</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#888;font-size:13px;margin-bottom:20px;position:relative;z-index:1;">Keep track of your medication schedule so you never miss a dose.</p>', unsafe_allow_html=True)
    with st.form("med_form"):
        col1, col2 = st.columns(2)
        with col1:
            med_name = st.text_input("Medication name", placeholder="e.g. Carbidopa/Levodopa")
        with col2:
            dosage = st.text_input("Dosage", placeholder="e.g. 25/100mg")
        time_of_day = st.selectbox("Time of day", ["Morning", "Afternoon", "Evening", "Night", "As needed"])
        submitted = st.form_submit_button("Add medication")
        if submitted:
            if med_name and dosage:
                if save_medication(st.session_state.user_email, med_name, dosage, time_of_day):
                    st.success("Medication added!")
                    st.rerun()
            else:
                st.warning("Please fill in the medication name and dosage.")
    st.markdown('<div class="section-title">Your medications</div>', unsafe_allow_html=True)
    meds = get_medications(st.session_state.user_email)
    if meds:
        for med in meds:
            col_a, col_b = st.columns([5, 1])
            with col_a:
                st.markdown(f"""
                <div class="tip-card">
                    <div class="tip-title">{med.get('med_name', '')} — {med.get('dosage', '')}</div>
                    <div class="tip-body">⏰ {med.get('time_of_day', '')}</div>
                </div>
                """, unsafe_allow_html=True)
            with col_b:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Remove", key=f"del_med_{med['id']}"):
                    delete_medication(med['id'])
                    st.rerun()
    else:
        st.markdown('<p style="color:#aaa;font-size:13px;">No medications added yet.</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── CHAT PAGES ──
else:
    sidebar()
    st.markdown('<div class="disclaimer">⚠️ For informational use only — always consult your neurologist for medical decisions.</div>', unsafe_allow_html=True)

    chat_col, tip_col = st.columns([2.2, 1])

    with chat_col:
        if not st.session_state.messages:
            st.markdown(f"""
            <div class="chat-hero">
                <span class="sparkle-icon">✨🧠✨</span>
                <div class="chat-hero-title">Hi there,</div>
                <div class="chat-hero-sub">How can I help you today?</div>
                <div class="chat-hero-desc">Your personal Parkinson's AI assistant is here to help you with your health questions.</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<p style='font-size:12px;color:#aaa;text-align:center;margin-bottom:10px;position:relative;z-index:1;'>💡 Try asking...</p>", unsafe_allow_html=True)
            s_col1, s_col2 = st.columns(2)
            for i, q in enumerate(SUGGESTED_QUESTIONS[st.session_state.page]):
                col = s_col1 if i % 2 == 0 else s_col2
                with col:
                    if st.button(q, key=f"sug_{i}", use_container_width=True):
                        st.session_state.messages.append({"role": "user", "content": q})
                        with st.spinner("Searching research papers..."):
                            hindi_instruction = "Respond in Hindi. " if st.session_state.hindi else ""
                            answer, sources = query_rag(hindi_instruction + PAGE_PROMPTS[st.session_state.page] + q, role=st.session_state.role)
                        st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})
                        st.rerun()
            st.markdown("<p style='font-size:11px;color:#ccc;text-align:center;margin-top:16px;'>🔒 Your conversations are private and secure</p>", unsafe_allow_html=True)
        else:
            for msg in st.session_state.messages:
                avatar = "🧠" if msg["role"] == "assistant" else "👤"
                with st.chat_message(msg["role"], avatar=avatar):
                    st.markdown(msg["content"])
                    if "sources" in msg and msg["sources"]:
                        st.markdown(f'<div class="source-box">📄 {" • ".join(msg["sources"])}</div>', unsafe_allow_html=True)

        placeholder = "Ask NeuroAid anything..." if not st.session_state.hindi else "कुछ भी पूछें..."
        if prompt := st.chat_input(placeholder):
            with st.chat_message("user", avatar="👤"):
                st.markdown(prompt)
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("assistant", avatar="🧠"):
                with st.spinner("Searching research papers..."):
                    hindi_instruction = "Respond in Hindi. " if st.session_state.hindi else ""
                    answer, sources = query_rag(hindi_instruction + PAGE_PROMPTS[st.session_state.page] + prompt, role=st.session_state.role)
                st.markdown(answer)
                if sources:
                    st.markdown(f'<div class="source-box">📄 {" • ".join(sources)}</div>', unsafe_allow_html=True)
            st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})

    with tip_col:
        st.markdown("<p style='font-size:12px;color:#888;margin-bottom:12px;font-weight:500;position:relative;z-index:1;'>📌 Helpful to know</p>", unsafe_allow_html=True)
        for title, body in PAGE_TIPS[st.session_state.page]:
            st.markdown(f'<div class="tip-card"><div class="tip-title">{title}</div><div class="tip-body">{body}</div></div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="tip-card" style="background:#EEEDFE;border-color:#CECBF6;">
            <div class="tip-title">🇮🇳 हिंदी support</div>
            <div class="tip-body" style="color:#534AB7;">Toggle Hindi mode in the sidebar for answers in Hindi.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.session_state.messages:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🗑️ Clear chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()