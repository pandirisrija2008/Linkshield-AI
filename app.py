
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="LinkShield AI | Cybersecurity",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #071426;
    color: #ffffff;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Header */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 22px;
    background: #0d2038;
    border: 1px solid #203b5c;
    border-radius: 14px;
    margin-bottom: 55px;
}

.logo {
    color: #ffffff;
    font-size: 23px;
    font-weight: 800;
}

.logo span {
    color: #36a3ff;
}

.nav-links {
    color: #b9c9dc;
    font-size: 14px;
    font-weight: 500;
}

/* Hero */
.hero {
    text-align: center;
    padding: 35px 10px 25px;
}

.tagline {
    display: inline-block;
    color: #5bb6ff;
    background: #102e4e;
    border: 1px solid #24547e;
    padding: 8px 16px;
    border-radius: 30px;
    font-size: 13px;
    margin-bottom: 20px;
}

.hero h1 {
    font-size: clamp(32px, 5vw, 54px);
    font-weight: 800;
    line-height: 1.2;
    color: #ffffff;
    margin-bottom: 18px;
}

.hero h1 span {
    color: #43aaff;
}

.hero p {
    color: #a9bad0;
    font-size: 16px;
    max-width: 680px;
    margin: auto;
    line-height: 1.8;
}

/* Scanner */
.scanner-box {
    background: #10243d;
    border: 1px solid #254566;
    padding: 25px;
    border-radius: 18px;
    margin-top: 30px;
    margin-bottom: 35px;
}

.section-title {
    color: #ffffff;
    font-size: 25px;
    font-weight: 700;
    margin-bottom: 8px;
}

.section-subtitle {
    color: #a9bad0;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Input */
div[data-testid="stTextInput"] input {
    background: #071426;
    color: white;
    border: 1px solid #345575;
    border-radius: 9px;
    height: 48px;
}

/* Buttons */
.stButton > button {
    background: #1687e8;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    height: 47px;
    width: 100%;
}

.stButton > button:hover {
    background: #0871c9;
    color: white;
    border: none;
}

/* Result */
.result-card {
    background: #10243d;
    border: 1px solid #284a6c;
    border-radius: 14px;
    padding: 22px;
    margin-top: 20px;
}

.risk-high {
    color: #ff6565;
    font-size: 20px;
    font-weight: 800;
}

.risk-low {
    color: #45d69a;
    font-size: 20px;
    font-weight: 800;
}

.risk-unknown {
    color: #ffc45c;
    font-size: 20px;
    font-weight: 800;
}

.result-text {
    color: #b9c9dc;
    font-size: 14px;
    line-height: 1.7;
}

/* Feature cards */
.feature-card {
    background: #10243d;
    border: 1px solid #254566;
    border-radius: 15px;
    padding: 23px;
    min-height: 190px;
    transition: 0.2s;
}

.feature-card:hover {
    border-color: #329fff;
    transform: translateY(-3px);
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 15px;
}

.feature-card h3 {
    color: #ffffff;
    font-size: 18px;
}

.feature-card p {
    color: #a9bad0;
    font-size: 13px;
    line-height: 1.7;
}

/* How it works */
.step-card {
    background: #0d2038;
    border: 1px solid #254566;
    border-radius: 13px;
    padding: 20px;
    text-align: center;
    min-height: 155px;
}

.step-number {
    color: #42aaff;
    font-size: 25px;
    font-weight: 800;
}

.step-card h4 {
    color: white;
    margin-top: 10px;
}

.step-card p {
    color: #a9bad0;
    font-size: 13px;
}

/* Footer */
.footer {
    text-align: center;
    background: #0d2038;
    border: 1px solid #203b5c;
    border-radius: 13px;
    padding: 25px;
    margin-top: 55px;
    color: #a9bad0;
    font-size: 13px;
}

.footer strong {
    color: #ffffff;
}

hr {
    border-color: #203b5c;
    margin-top: 40px;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# NAVIGATION BAR
# --------------------------------------------------
st.markdown("""
<div class="navbar">
    <div class="logo">🛡️ LinkShield <span>AI</span></div>
    <div class="nav-links">
        HOME &nbsp;&nbsp; | &nbsp;&nbsp;
        URL SCANNER &nbsp;&nbsp; | &nbsp;&nbsp;
        CYBER AWARENESS &nbsp;&nbsp; | &nbsp;&nbsp;
        PHISHING QUIZ
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.markdown("""
<div class="hero">
    <div class="tagline">🔒 YOUR DIGITAL SAFETY STARTS HERE</div>

    <h1>
        Don't Trust Every Link.<br>
        <span>Verify Before You Click.</span>
    </h1>

    <p>
        Stay one step ahead of cyber threats. Check suspicious URLs,
        understand online risks and build safer browsing habits
        with LinkShield AI.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# URL SCANNER SECTION
# --------------------------------------------------
st.markdown("""
<div class="scanner-box">
    <div class="section-title">🔍 URL Security Scanner</div>
    <div class="section-subtitle">
        Enter a website link below to see a sample security analysis.
    </div>
</div>
""", unsafe_allow_html=True)

url = st.text_input(
    "Website URL",
    placeholder="https://example.com",
    label_visibility="collapsed"
)

scan_button = st.button("🛡️ Scan Link", use_container_width=True)


# --------------------------------------------------
# DEMONSTRATION SCAN RESULTS
# --------------------------------------------------
if scan_button:

    if not url.strip():
        st.warning("Please enter a URL before scanning.")

    elif " " in url.strip():
        st.error("Please enter a valid URL without spaces.")

    else:
        # FRONTEND DEMO ONLY:
        # Replace this section later with your real scanner.
        sample_url = url.lower().strip()

        if "demo-high-risk" in sample_url:
            category = "HIGH RISK"
            css_class = "risk-high"
            description = (
                "This is a demonstration result showing a potentially "
                "dangerous link. Avoid opening suspicious links."
            )
            icon = "🚨"

        elif "demo-unknown" in sample_url:
            category = "INCONCLUSIVE"
            css_class = "risk-unknown"
            description = (
                "The demonstration scanner cannot determine the safety "
                "of this link. More information is required."
            )
            icon = "⚠️"

        else:
            category = "LOW RISK"
            css_class = "risk-low"
            description = (
                "This is a sample low-risk result. No known warning "
                "is displayed by this demonstration interface."
            )
            icon = "✅"

        st.markdown(f"""
        <div class="result-card">
            <div style="color:#a9bad0;font-size:13px;">
                SCAN DEMONSTRATION RESULT
            </div>
            <h3 style="color:white;margin-top:10px;">
                {icon} Security Analysis
            </h3>
            <div class="{css_class}">{category}</div>
            <p class="result-text">{description}</p>
            <p class="result-text">
                <b>Submitted URL:</b> {url}
            </p>
            <p style="color:#6e8ca9;font-size:12px;">
                Demo mode only — this result does not verify the actual URL.
            </p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# RISK CATEGORIES
# --------------------------------------------------
st.markdown("<hr>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Understanding Risk Levels</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Know what each scan category means.</div>',
    unsafe_allow_html=True
)

risk1, risk2, risk3 = st.columns(3)

with risk1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚨</div>
        <h3 style="color:#ff6565;">High Risk</h3>
        <p>
            Indicators suggest the link may be malicious or associated
            with phishing activity. Avoid interacting with it.
        </p>
    </div>
    """, unsafe_allow_html=True)

with risk2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">✅</div>
        <h3 style="color:#45d69a;">Low Risk</h3>
        <p>
            No warning indicators were found in the available checks.
            This does not guarantee that the website is safe.
        </p>
    </div>
    """, unsafe_allow_html=True)

with risk3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚠️</div>
        <h3 style="color:#ffc45c;">Inconclusive</h3>
        <p>
            There is not enough information to determine the link's
            safety. Treat it carefully.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# FEATURES SECTION
# --------------------------------------------------
st.markdown("<hr>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Explore LinkShield AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Tools designed to make your digital life safer.</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🔎</div>
        <h3>URL Scanner</h3>
        <p>
            Analyse website links and identify suspicious URL patterns
            through our security scanning system.
        </p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📚</div>
        <h3>Cyber Awareness</h3>
        <p>
            Learn about phishing, online scams, password safety
            and responsible internet usage.
        </p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <h3>Phishing Quiz</h3>
        <p>
            Test your cybersecurity knowledge and improve your
            ability to recognise suspicious online activity.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# HOW LINKSHIELD WORKS
# --------------------------------------------------
st.markdown("<hr>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">How LinkShield Works</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Three simple steps towards safer browsing.</div>',
    unsafe_allow_html=True
)

s1, s2, s3 = st.columns(3)

with s1:
    st.markdown("""
    <div class="step-card">
        <div class="step-number">01</div>
        <h4>Enter the URL</h4>
        <p>Paste the website link you want to check.</p>
    </div>
    """, unsafe_allow_html=True)

with s2:
    st.markdown("""
    <div class="step-card">
        <div class="step-number">02</div>
        <h4>Analyse the Link</h4>
        <p>The connected scanner checks available security indicators.</p>
    </div>
    """, unsafe_allow_html=True)

with s3:
    st.markdown("""
    <div class="step-card">
        <div class="step-number">03</div>
        <h4>View the Result</h4>
        <p>Understand the risk category and make an informed decision.</p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<div class="footer">
    <div class="logo">🛡️ LinkShield <span>AI</span></div>

    <p>
        Making the internet a safer place, one link at a time.
    </p>

    <p>
        <strong>LinkShield AI</strong> |
        Cybersecurity Hackathon Project
    </p>

    <p>
        © 2026 LinkShield AI. Built for safer digital experiences.
    </p>
</div>
""", unsafe_allow_html=True)

