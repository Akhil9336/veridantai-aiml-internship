import streamlit as st
import requests

st.set_page_config(
    page_title="Housely | Property Intelligence",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

API_URL = "http://127.0.0.1:8000"
HEALTH_URL = f"{API_URL}/health"
PREDICT_URL = f"{API_URL}/predict"

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None
if "last_payload" not in st.session_state:
    st.session_state.last_payload = None

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {--ink:#17243b;--muted:#66758b;--line:#e1e7ef;--blue:#315ee8;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;}
.stApp{background:radial-gradient(circle at 8% 3%,rgba(49,94,232,.08),transparent 25rem),radial-gradient(circle at 94% 18%,rgba(27,154,136,.07),transparent 22rem),#f4f6f9;color:var(--ink);}
[data-testid="stHeader"]{background:rgba(244,246,249,.86);}
.block-container{max-width:1180px;padding-top:2rem;padding-bottom:3.5rem;}
.topline{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:22px;}
.brand{display:flex;align-items:center;gap:11px;color:var(--ink);font-family:Manrope,sans-serif;font-size:20px;font-weight:800;letter-spacing:-.6px;}
.brand-mark{display:grid;place-items:center;width:38px;height:38px;border-radius:12px;color:white;background:linear-gradient(145deg,#315ee8,#183b9e);box-shadow:0 7px 18px rgba(49,94,232,.22);font-size:19px;}
.top-meta{color:#718096;font-size:11px;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;}
.hero{position:relative;overflow:hidden;display:grid;grid-template-columns:1.35fr .65fr;gap:26px;align-items:center;padding:42px 44px;border-radius:25px;color:#fff;background:linear-gradient(118deg,#101d38 0%,#173762 58%,#24588a 100%);box-shadow:0 18px 48px rgba(20,43,78,.16);margin-bottom:22px;}
.hero:after{content:"";position:absolute;width:330px;height:330px;right:-95px;top:-145px;border:1px solid rgba(255,255,255,.13);border-radius:50%;box-shadow:0 0 0 35px rgba(255,255,255,.035),0 0 0 72px rgba(255,255,255,.025);pointer-events:none;}
.eyebrow{display:inline-flex;padding:7px 12px;border:1px solid rgba(255,255,255,.2);border-radius:30px;background:rgba(255,255,255,.08);color:#c9dcf8;font-size:10px;font-weight:800;letter-spacing:1.25px;text-transform:uppercase;}
.hero h1{margin:18px 0 10px;color:#fff;font-family:Manrope,sans-serif;font-size:clamp(32px,4vw,48px);font-weight:800;line-height:1.08;letter-spacing:-1.8px;}
.hero p{max-width:590px;margin:0;color:#c4d3e8;font-size:15px;line-height:1.75;}
.hero-aside{position:relative;z-index:1;justify-self:end;width:min(100%,245px);padding:19px;border:1px solid rgba(255,255,255,.16);border-radius:18px;background:rgba(255,255,255,.075);}
.hero-aside .small{color:#a9c0df;font-size:10px;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;}
.hero-aside .big{margin:8px 0 4px;color:white;font-family:Manrope,sans-serif;font-size:27px;font-weight:800;}
.hero-aside .note{color:#c4d3e8;font-size:12px;line-height:1.5;}
.status-row{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 16px;margin:0 0 28px;border:1px solid #dce8e7;border-radius:13px;background:#f0faf7;color:#176b5f;font-size:13px;font-weight:700;}
.status-left{display:flex;align-items:center;gap:9px;}
.status-dot{width:8px;height:8px;border-radius:50%;background:#20a486;box-shadow:0 0 0 4px rgba(32,164,134,.12);}
.status-right{color:#68877f;font-size:11px;font-weight:600;}
.section-kicker{margin:0 0 5px;color:#315ee8;font-size:10px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;}
.section-title{margin:0;color:var(--ink);font-family:Manrope,sans-serif;font-size:25px;font-weight:800;letter-spacing:-.7px;}
.section-copy{margin:5px 0 18px;color:var(--muted);font-size:13px;}
div[data-testid="stForm"]{padding:25px 27px 22px;border:1px solid var(--line);border-radius:19px;background:rgba(255,255,255,.96);box-shadow:0 8px 26px rgba(25,45,75,.045);}
div[data-testid="stForm"] label,div[data-testid="stForm"] label p{color:#34445b!important;font-size:13px!important;font-weight:650!important;}
div[data-testid="stNumberInput"] input{min-height:43px;border:1px solid #dce3ed;border-radius:10px;background:#fbfcfe;color:#17243b!important;font-weight:650;}
.input-group-title{margin:3px 0 13px;color:#17243b;font-family:Manrope,sans-serif;font-size:15px;font-weight:800;}
.input-group-caption{margin:-8px 0 14px;color:#8491a3;font-size:11px;}
.stFormSubmitButton>button{min-height:49px;border:0;border-radius:11px;background:linear-gradient(100deg,#315ee8,#397be8);color:white;font-size:14px;font-weight:800;box-shadow:0 8px 18px rgba(49,94,232,.2);}
.stFormSubmitButton>button:hover{color:white;background:#244fc8;}
.result-shell{position:relative;overflow:hidden;margin-top:25px;padding:28px 31px;border-radius:20px;background:linear-gradient(120deg,#10213e,#1c4777);box-shadow:0 14px 32px rgba(16,33,62,.16);}
.result-shell:after{content:"";position:absolute;right:-45px;bottom:-115px;width:260px;height:260px;border:1px solid rgba(255,255,255,.13);border-radius:50%;box-shadow:0 0 0 28px rgba(255,255,255,.035),0 0 0 58px rgba(255,255,255,.025);}
.result-label{position:relative;z-index:1;color:#bcd0ec;font-size:10px;font-weight:800;letter-spacing:1.35px;text-transform:uppercase;}
.result-price{position:relative;z-index:1;margin:10px 0 7px;color:#fff;font-family:Manrope,sans-serif;font-size:clamp(34px,5vw,48px);font-weight:800;letter-spacing:-1.5px;}
.result-note{position:relative;z-index:1;color:#c3d3e9;font-size:12px;}
div[data-testid="stMetric"]{padding:17px 18px;border:1px solid #e0e6ef;border-radius:14px;background:#fff;box-shadow:0 5px 15px rgba(25,45,75,.035);}
div[data-testid="stMetricLabel"],div[data-testid="stMetricLabel"] p{color:#69788e!important;font-size:11px!important;font-weight:750!important;letter-spacing:.4px;}
div[data-testid="stMetricValue"],div[data-testid="stMetricValue"] div{color:#17243b!important;font-family:Manrope,sans-serif;font-size:23px!important;font-weight:800!important;}
div[data-testid="stExpander"]{border:1px solid #e0e6ef;border-radius:12px;background:#fff;}
div[data-testid="stExpander"] summary,div[data-testid="stExpander"] summary p{color:#263750!important;font-weight:700!important;}
.footer{margin-top:42px;padding-top:19px;border-top:1px solid #e1e7ef;color:#8390a2;text-align:center;font-size:11px;line-height:1.8;}
@media(max-width:760px){.hero{grid-template-columns:1fr;padding:28px 24px}.hero-aside{justify-self:start}.block-container{padding-left:1rem;padding-right:1rem}}
</style>
""", unsafe_allow_html=True)

st.html("""
<div class="topline">
  <div class="brand"><span class="brand-mark">⌂</span> HOUSELY</div>
  <div class="top-meta">CALIFORNIA · PROPERTY INTELLIGENCE</div>
</div>
<section class="hero">
  <div>
    <div class="eyebrow">✦ &nbsp; MACHINE LEARNING · PROPERTY INSIGHTS</div>
    <h1>Understand the value<br>behind every address.</h1>
    <p>Explore an estimated median house value using California district characteristics and a trained HistGradientBoosting prediction model.</p>
  </div>
  <div class="hero-aside">
    <div class="small">Prediction engine</div>
    <div class="big">HistGradient</div>
    <div class="note">FastAPI-powered inference · Scikit-learn model</div>
  </div>
</section>
""")

api_ready = False
try:
    health_response = requests.get(HEALTH_URL, timeout=4)
    health_response.raise_for_status()
    api_ready = bool(health_response.json().get("model_loaded"))
except (requests.exceptions.RequestException, ValueError):
    api_ready = False

if api_ready:
    st.html("""
    <div class="status-row">
      <div class="status-left"><span class="status-dot"></span> Prediction service online</div>
      <div class="status-right">API reachable · Model loaded</div>
    </div>
    """)
else:
    st.error("Prediction service is unavailable. Start FastAPI with `python -m uvicorn app.main:app --reload`.")

st.markdown(
    '<div class="section-kicker">01 / DISTRICT PROFILE</div>'
    '<div class="section-title">Build your property profile</div>'
    '<div class="section-copy">Enter the district-level characteristics below. All values are sent to the prediction API.</div>',
    unsafe_allow_html=True,
)

with st.form("housing_form", clear_on_submit=False):
    st.markdown('<div class="input-group-title">⌂ &nbsp; Housing & household</div>', unsafe_allow_html=True)
    st.markdown('<div class="input-group-caption">Residential characteristics and household composition</div>', unsafe_allow_html=True)
    left, right = st.columns(2, gap="large")
    with left:
        houseage = st.number_input("Median house age (years)", min_value=0.0, max_value=100.0, value=25.0, step=1.0)
        averooms = st.number_input("Average rooms", min_value=0.01, value=6.0, step=0.1)
        avebedrms = st.number_input("Average bedrooms", min_value=0.0, value=1.0, step=0.1)
        aveoccup = st.number_input("Average occupancy", min_value=0.01, value=3.0, step=0.1)
    with right:
        medinc = st.number_input("Median income · × $10,000", min_value=0.0, value=5.0, step=0.1)
        population = st.number_input("District population", min_value=0.0, value=1000.0, step=50.0)
        latitude = st.number_input("Latitude", min_value=-90.0, max_value=90.0, value=34.05, step=0.01, format="%.2f")
        longitude = st.number_input("Longitude", min_value=-180.0, max_value=180.0, value=-118.25, step=0.01, format="%.2f")
    st.markdown("---")
    submitted = st.form_submit_button("✦   Calculate estimated property value", use_container_width=True)

if submitted:
    payload = {
        "MedInc": medinc,
        "HouseAge": houseage,
        "AveRooms": averooms,
        "AveBedrms": avebedrms,
        "Population": population,
        "AveOccup": aveoccup,
        "Latitude": latitude,
        "Longitude": longitude,
    }
    try:
        with st.spinner("Evaluating district characteristics..."):
            response = requests.post(PREDICT_URL, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()
        st.session_state.prediction_result = result
        st.session_state.last_payload = payload
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to FastAPI. Check that the API server is running.")
    except requests.exceptions.HTTPError:
        try:
            detail = response.json().get("detail", response.text)
        except (ValueError, AttributeError):
            detail = response.text
        st.error(f"Prediction request rejected: {detail}")
    except requests.exceptions.RequestException as error:
        st.error(f"Prediction request failed: {error}")
    except (KeyError, TypeError, ValueError):
        st.error("The API returned an unexpected response. Check the prediction endpoint.")

result = st.session_state.prediction_result
if result is not None:
    price = float(result["predicted_price"])
    currency = str(result.get("currency", "USD"))
    st.markdown(
        '<div class="section-kicker" style="margin-top:30px;">02 / MODEL OUTPUT</div>'
        '<div class="section-title">Your estimated value</div>'
        '<div class="section-copy">A model-generated estimate based on the submitted district profile.</div>',
        unsafe_allow_html=True,
    )
    st.html(f"""
    <div class="result-shell">
      <div class="result-label">✦ &nbsp; ESTIMATED MEDIAN HOUSE VALUE</div>
      <div class="result-price">${price:,.2f}</div>
      <div class="result-note">Currency: {currency} &nbsp;·&nbsp; Model: HistGradientBoosting</div>
    </div>
    """)
    m1, m2, m3 = st.columns(3, gap="medium")
    m1.metric("ESTIMATED VALUE", f"${price:,.0f}")
    m2.metric("CURRENCY", currency)
    m3.metric("MODEL", "HistGradient")
    with st.expander("Review submitted district characteristics"):
        st.json(st.session_state.last_payload)

st.html("""
<div class="footer">
  <strong>HOUSELY</strong> &nbsp;·&nbsp; CALIFORNIA HOUSING VALUE ESTIMATOR<br>
  Built with Streamlit, FastAPI and Scikit-learn · Estimates are model outputs, not appraisals.
</div>
""")
