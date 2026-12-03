"""Shared presentation: the ShopImpact "Slate Studio" design system.

A calm, gallery-like interface: a matte slate canvas lit by a soft spotlight, faint
concentric rings, slow drifting dust that moves away from the pointer and ripples on a
tap, a thin left rail with a menu button and rotated quick links, a top bar with a
wordmark and underline navigation, and flat hairline panels in DM Sans. Pip the plant
pal stands centre stage like a 3D gallery piece. Native Streamlit controls keep their
semantics; decorative HTML is aria-hidden or carries plain text, so meaning never depends
on colour or motion. Nothing here changes how purchases, estimates, goals or accounts work.
"""
import json
import re
from html import escape
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

import pet_ui

ROOT = Path(__file__).resolve().parent

# Soft, muted category palette shared by every chart (text labels always accompany colour).
CATEGORY_COLORS = {
    "New clothing": "#E59A86",
    "Second-hand clothing": "#9FD8B4",
    "Leather footwear": "#D7B58C",
    "New electronics": "#B4A7E6",
    "Refurbished electronics": "#8FCFD6",
    "Single-use household goods": "#E8C872",
    "Reusable household goods": "#B7DB9C",
    "Repair services": "#9DB9E6",
}
CATEGORY_ICONS = {
    "New clothing": "👕", "Second-hand clothing": "🧥", "Leather footwear": "👞",
    "New electronics": "💻", "Refurbished electronics": "🔋", "Single-use household goods": "🧴",
    "Reusable household goods": "🫙", "Repair services": "🧵",
}
NAV = [("Dashboard", "Dashboard"), ("Wishlist", "Mindful wishlist"), ("Insights", "Insights"),
       ("Journey", "Eco journey"), ("History", "History & backups"), ("Guide", "How it works")]


def theme_name():
    """Return the selected visual theme, defaulting to the standard appearance."""
    return st.session_state.get("visual_theme", "Normal")


def motion_on():
    """Return whether animated scenery is enabled for this browser session."""
    return st.session_state.get("scenery_motion", True)


def chart_ink(high_contrast=False):
    """Chart text colour for the current surface (white in high contrast, dark on the light Day theme)."""
    if high_contrast:
        return "#FFFFFF"
    return "#26323A" if theme_name() == "Day" else "#EEF2F4"


def theme_controls():
    """Theme and animation choices remain in this browser session."""
    requested = st.query_params.get("theme")
    if "visual_theme" not in st.session_state and requested in ("Normal", "Day", "Night", "Earth"):
        st.session_state.visual_theme = requested  # e.g. ?theme=Day opens the app in the Day theme
    with st.sidebar:
        with st.expander("🎨 Theme & animation", expanded=False):
            theme = st.selectbox("Theme", ["Normal", "Day", "Night", "Earth"], key="visual_theme",
                                 help="Normal: slate studio · Day: misty light · Night: charcoal with teal light · Earth: forest green, wheat and soil brown")
            motion = st.checkbox("Animated scenery", value=True, key="scenery_motion",
                                 help="Turns off the drifting dust, rings and interface animations. Your device's reduced-motion setting is respected too.")
            st.caption("Applies to this session, including sign-in. Tap anywhere on the background for a ripple.")
    paused = "" if motion else " si-paused"
    scene = {"Night": "night", "Day": "day", "Earth": "earth"}.get(theme, "slate")
    st.markdown(f'<div class="si-scenery si-{scene}{paused}" aria-hidden="true"></div>', unsafe_allow_html=True)
    if not motion:
        st.markdown("<style>.stApp *,.stApp *::before,.stApp *::after{animation:none!important;transition:none!important;}</style>",
                    unsafe_allow_html=True)
    _inject_fx()


BASE_CSS = r"""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap');
@property --si-n {syntax:'<integer>';initial-value:0;inherits:false;}
html,body {background:#3E4B53;}
.stApp {
  --si-ink:#EEF2F4; --si-muted:#B3C0C6; --si-dim:#8C9BA3; --si-line:rgba(255,255,255,.08); --si-line-2:rgba(255,255,255,.16);
  --si-surface:rgba(255,255,255,.045); --si-solid:#3E4B53; --si-raise:#5E6E77; --si-raise-2:#6E7F88; --si-chip:rgba(255,255,255,.07);
  --si-accent:#9FD8B4; --si-leaf-soft:rgba(159,216,180,.16); --si-moss:#9FD8B4; --si-amber:#E8C872; --si-clay:#E59A86;
  --si-bg-1:#55656D; --si-bg-2:#3E4B53; --si-bg-3:#354148;
  --si-shadow:0 30px 60px -34px rgba(0,0,0,.55);
  --si-radius:6px; --si-ease:cubic-bezier(.16,1,.3,1); --si-rail:84px;
  --si-serif:'DM Sans',ui-sans-serif,system-ui,sans-serif; --si-sans:'DM Sans',ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif; --si-mono:'DM Sans',ui-sans-serif,sans-serif;
  background:transparent!important; color:var(--si-ink); font-family:var(--si-sans); counter-reset:sisec; font-size:17px;
}
.stApp [data-testid="stAppViewContainer"],.stApp [data-testid="stMain"],.stApp [data-testid="stBottom"] > div {background:transparent!important;}
.stApp p,.stApp li,.stApp label,.stApp input,.stApp textarea,.stApp button,.stApp [data-baseweb="tab"] p {font-family:var(--si-sans);}
.stApp h1,.stApp h2,.stApp h3,.stApp h4 {font-family:var(--si-sans);font-weight:600;letter-spacing:-.025em;color:var(--si-ink);}
.stApp h1 {font-size:clamp(2.2rem,4vw,3.4rem);line-height:1.06;}
.stApp [data-testid="stHeader"] {background:transparent;}
.stApp [data-testid="stMain"] {padding-left:var(--si-rail);transition:padding .4s var(--si-ease);}
body:has([data-testid="stSidebar"][aria-expanded="true"]) .stApp [data-testid="stMain"] {padding-left:0;}
.stApp [data-testid="stExpandSidebarButton"],.stApp [data-testid="stSidebarCollapsedControl"],.stApp [data-testid="collapsedControl"] {opacity:0;pointer-events:none;}
@media (max-width:760px) {.stApp [data-testid="stExpandSidebarButton"],.stApp [data-testid="stSidebarCollapsedControl"],.stApp [data-testid="collapsedControl"] {opacity:1;pointer-events:auto;}}
.stApp [data-testid="stMainBlockContainer"] {max-width:1400px;padding-top:1.6rem;padding-bottom:7rem;position:relative;z-index:2;}
.stApp [data-testid="stCaptionContainer"] {opacity:1;}
.stApp [data-testid="stCaptionContainer"] p {color:var(--si-dim);line-height:1.6;}
.stApp a {color:var(--si-ink);text-underline-offset:3px;}
::selection {background:#DCE6EA;color:#26323A;}

/* Sidebar: the settings drawer the rail's menu button opens */
.stApp [data-testid="stSidebar"] {background:rgba(53,65,72,.96);border-right:1px solid var(--si-line);backdrop-filter:blur(18px);}
.stApp [data-testid="stSidebar"] [data-testid="stExpander"] {background:var(--si-surface);}
.si-side-brand {display:flex;align-items:baseline;gap:10px;margin:4px 0 6px;}
.si-side-brand b {font-size:1.5rem;font-weight:500;color:var(--si-ink);letter-spacing:-.02em;}
.si-side-brand b span,.si-word span {color:var(--si-dim);}
.si-side-brand small {color:var(--si-dim);font-size:.64rem;letter-spacing:.18em;text-transform:uppercase;}
.si-user {display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:var(--si-radius);background:var(--si-surface);border:1px solid var(--si-line);margin:14px 0 10px;}
.si-avatar {width:38px;height:38px;border-radius:6px;display:grid;place-items:center;font-weight:600;font-size:1.05rem;color:var(--si-ink);background:var(--si-raise);flex:none;}
.si-user b {color:var(--si-ink);display:block;font-size:.95rem;font-weight:600;}
.si-user small {color:var(--si-muted);font-size:.78rem;}

/* Flat hairline panels */
.stApp [data-testid="stMetric"] {background:var(--si-surface);border:1px solid var(--si-line);border-radius:var(--si-radius);padding:22px 24px;min-height:128px;position:relative;overflow:hidden;}
.stApp [data-testid="stMetricLabel"] p {color:var(--si-dim);font-size:.7rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;}
.stApp [data-testid="stMetricValue"],.stApp [data-testid="stMetricValue"] div,.stApp [data-testid="stMetricValue"] p {font-size:clamp(1.6rem,2.4vw,2.3rem);font-weight:500;letter-spacing:-.03em;color:var(--si-ink);}
.st-key-kpis [data-testid="stMetric"]::after {position:absolute;right:20px;top:18px;font-size:1.15rem;opacity:.85;}
.st-key-kpis [data-testid="stColumn"]:nth-child(1) [data-testid="stMetric"]::after {content:"💸";}
.st-key-kpis [data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"]::after {content:"☁️";}
.st-key-kpis [data-testid="stColumn"]:nth-child(3) [data-testid="stMetric"]::after {content:"♻️";}
.stApp [data-testid="stForm"] {padding:26px;background:var(--si-surface);border:1px solid var(--si-line);border-radius:var(--si-radius);}
.stApp [data-testid="stExpander"] {border:1px solid var(--si-line);border-radius:var(--si-radius);background:var(--si-surface);overflow:hidden;}
.stApp [data-testid="stExpander"] summary:hover {background:var(--si-chip);}
.stApp [class*="st-key-card"] {background:var(--si-surface);border:1px solid var(--si-line);border-radius:var(--si-radius);padding:26px 28px;}
.stApp .st-key-card_add {background:linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.03));box-shadow:var(--si-shadow);}
.stApp [data-testid="stAlert"] {border-radius:var(--si-radius);}
.stApp [data-testid="stAlert"] [data-testid="stAlertContainer"],.stApp [data-testid="stAlertContentInfo"] {background:var(--si-surface)!important;color:var(--si-ink)!important;}
.stApp [data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) {background:var(--si-surface)!important;border:1px solid var(--si-line);border-left:3px solid var(--si-ink);}
.stApp [data-testid="stAlertContentInfo"] p {color:var(--si-ink)!important;}
.stApp [class*="st-key-card_glance"],.stApp [class*="st-key-card_trend"],.stApp [class*="st-key-card_mood"] {
  background:radial-gradient(60% 80% at 30% 0%,rgba(255,255,255,.07),transparent 70%),linear-gradient(180deg,rgba(0,0,0,.10),rgba(0,0,0,.18));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.06),0 40px 80px -50px rgba(0,0,0,.7);padding:22px 24px 14px;}
.stApp [data-testid="stVegaLiteChart"] canvas,.stApp [data-testid="stVegaLiteChart"] svg {filter:drop-shadow(0 0 14px rgba(159,216,180,.16)) drop-shadow(0 18px 24px rgba(0,0,0,.25));}
.stApp [data-testid="stDataFrame"] {border-radius:var(--si-radius);overflow:hidden;border:1px solid var(--si-line);}
.stApp [data-testid="stVegaLiteChart"],.stApp [data-testid="stArrowVegaLiteChart"] {background:transparent;}
.stApp [data-baseweb="input"],.stApp [data-baseweb="select"] > div,.stApp [data-baseweb="textarea"],.stApp [data-baseweb="base-input"] {
  border-radius:5px;background:rgba(0,0,0,.14);border-color:var(--si-line-2);}
.stApp [data-baseweb="input"]:focus-within,.stApp [data-baseweb="select"] > div:focus-within {border-color:var(--si-ink);box-shadow:0 0 0 2px rgba(255,255,255,.12);}

/* Dropdown menus and popovers: solid panels so options never blend into the page */
[data-baseweb="popover"] [data-baseweb="menu"],[data-baseweb="popover"] ul[role="listbox"],[data-baseweb="popover"] > div > div {background:#46555D!important;}
[data-baseweb="popover"] li[role="option"] {color:#EEF2F4!important;background:transparent;}
[data-baseweb="popover"] li[role="option"]:hover,[data-baseweb="popover"] li[aria-selected="true"] {background:#5E6E77!important;}

/* Buttons: matte slate rectangles, like "Start work" */
.stApp button {border-radius:5px;font-weight:500;transition:transform .3s var(--si-ease),background-color .2s ease,border-color .2s ease,color .2s ease,box-shadow .3s ease;}
.stApp [data-testid="stBaseButton-secondary"],.stApp [data-testid="stBaseButton-secondaryFormSubmit"] {background:var(--si-raise);border:0;color:var(--si-ink);}
.stApp [data-testid="stBaseButton-secondary"]:hover,.stApp [data-testid="stBaseButton-secondaryFormSubmit"]:hover {background:var(--si-raise-2);color:var(--si-ink);transform:translateY(-2px);}
.stApp [data-testid="stBaseButton-primary"],.stApp [data-testid="stBaseButton-primaryFormSubmit"],.stApp button[kind="primary"] {
  background:var(--si-ink);border:0;color:var(--si-solid);box-shadow:0 16px 34px -18px rgba(0,0,0,.6);}
.stApp [data-testid="stBaseButton-primary"] p,.stApp [data-testid="stBaseButton-primaryFormSubmit"] p,.stApp button[kind="primary"] p {color:var(--si-solid);font-weight:600;}
.stApp [data-testid="stBaseButton-primary"]:hover,.stApp [data-testid="stBaseButton-primaryFormSubmit"]:hover {transform:translateY(-2px);background:#FFFFFF;color:var(--si-solid);}
.stApp button:active {transform:scale(.98);}
.stApp button:focus-visible,.stApp input:focus-visible,.stApp textarea:focus-visible,.stApp a:focus-visible {outline:2px solid var(--si-ink);outline-offset:3px;}

/* Tabs: an underline nav, like Home · Gallery · Tutorials */
.stApp [data-baseweb="tab-list"],.stApp [role="tablist"] {gap:6px;padding:0 0 2px;background:transparent;border-bottom:1px solid var(--si-line);overflow-x:auto;width:100%;}
.stApp [data-baseweb="tab"],.stApp [role="tab"] {padding:12px 16px 14px;border-radius:0;height:auto;background:transparent!important;position:relative;}
.stApp [data-baseweb="tab"] p,.stApp [role="tab"] p {font-weight:500;font-size:.95rem;color:var(--si-muted);transition:color .3s;}
.stApp [data-baseweb="tab"]:hover p,.stApp [role="tab"]:hover p {color:var(--si-ink);}
.stApp [data-baseweb="tab"][aria-selected="true"] p,.stApp [role="tab"][aria-selected="true"] p {color:var(--si-ink);}
.stApp [data-baseweb="tab"]::after,.stApp [role="tab"]::after {content:"";position:absolute;left:50%;bottom:2px;width:0;height:2px;background:var(--si-ink);transform:translateX(-50%);transition:width .4s var(--si-ease);}
.stApp [data-baseweb="tab"][aria-selected="true"]::after,.stApp [role="tab"][aria-selected="true"]::after {width:26px;}
.stApp [data-baseweb="tab-highlight"],.stApp [data-baseweb="tab-border"],.stApp [role="tablist"] + [aria-hidden="true"] {display:none;}
.stApp [data-testid="stTabs"] [role="tabpanel"] {padding-top:22px;}

/* Hero: top bar, three columns with Pip centre stage, and an events/news strip */
.si-hero {position:relative;overflow:hidden;border-radius:4px;margin-bottom:34px;color:var(--si-ink);isolation:isolate;border:1px solid var(--si-line);
  background:radial-gradient(48% 58% at 50% 52%,rgba(255,255,255,.12),transparent 70%),linear-gradient(180deg,var(--si-bg-1),var(--si-bg-2));box-shadow:0 60px 120px -60px rgba(0,0,0,.6);}
.si-top {display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:24px;padding:20px 30px;}
/* The sticky page bar stops just below Streamlit's header, and the header's empty area lets clicks through,
   so the toolbar can never cover the page links. */
.stApp [data-testid="stElementContainer"]:has(.si-pagebar) {position:sticky;top:3.9rem;z-index:60;}
.stApp [data-testid="stHeader"],.stApp [data-testid="stToolbar"] {pointer-events:none;}
.stApp [data-testid="stHeader"] button,.stApp [data-testid="stHeader"] a,.stApp [data-testid="stToolbar"] button,.stApp [data-testid="stToolbar"] a,
.stApp [data-testid="stToolbarActions"] *,.stApp [data-testid="stMainMenu"] * {pointer-events:auto;}
/* On desktop the hidden sidebar arrow must stay click-through, or it covers the rail's settings button. */
@media (min-width:761px) {.stApp [data-testid="stHeader"] [data-testid="stExpandSidebarButton"],
  .stApp [data-testid="stHeader"] [data-testid="stExpandSidebarButton"] * {pointer-events:none;}}
.si-pagebar {border-radius:4px;border:1px solid var(--si-line);background:linear-gradient(180deg,var(--si-bg-1),var(--si-bg-2));
  box-shadow:0 26px 60px -34px rgba(0,0,0,.6);backdrop-filter:blur(14px);}
.si-pagebar {grid-template-columns:auto 1fr;}
.si-pagebar .si-nav {flex-wrap:nowrap;justify-content:flex-end;padding-right:6px;}
.si-nav a:focus-visible,.si-cta:focus-visible {outline:2px solid var(--si-ink);outline-offset:4px;}
.stApp:has(.si-pagebar) [data-testid="stTabs"] [role="tablist"],.stApp:has(.si-pagebar) [data-testid="stTabs"] [data-baseweb="tab-list"],
.stApp:has(.si-pagebar) [data-testid="stTabs"] [data-baseweb="tab-border"] {position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0 0 0 0);clip-path:inset(50%);padding:0!important;border:0!important;}
.stApp:has(.si-pagebar) [data-testid="stTabs"] [role="tabpanel"] {padding-top:8px;}
.stApp:has(.si-pagebar) [data-testid="stTabsScrollLeft"],.stApp:has(.si-pagebar) [data-testid="stTabsScrollRight"] {display:none!important;}
.si-word {font-size:1.95rem;font-weight:500;letter-spacing:-.035em;color:var(--si-ink);}
.si-nav {display:flex;justify-content:center;gap:34px;flex-wrap:wrap;}
.si-nav a {position:relative;font-size:.93rem;color:var(--si-muted);text-decoration:none;cursor:pointer;padding:6px 0;transition:color .3s;}
.si-nav a:hover,.si-nav a.on {color:var(--si-ink);}
.si-nav a::after {content:"";position:absolute;left:50%;bottom:-10px;width:0;height:2px;background:var(--si-ink);transform:translateX(-50%);transition:width .4s var(--si-ease);}
.si-nav a.on::after,.si-nav a:hover::after {width:24px;}
.si-cta,.si-btn {display:inline-flex;align-items:center;gap:8px;padding:15px 26px;border-radius:4px;background:var(--si-raise);color:var(--si-ink)!important;text-decoration:none!important;
  font-size:.93rem;font-weight:500;cursor:pointer;transition:background .2s,transform .3s var(--si-ease);}
.si-cta:hover,.si-btn:hover {background:var(--si-raise-2);transform:translateY(-2px);}
.si-hero-body {display:grid;grid-template-columns:1fr 1.25fr 1fr;align-items:center;gap:20px;padding:34px 38px 26px;min-height:460px;}
.si-idx {font-size:1rem;margin:0 0 10px;color:var(--si-ink);}
.si-idx-bar {height:2px;background:var(--si-line-2);max-width:210px;position:relative;margin-bottom:22px;}
.si-idx-bar i {position:absolute;left:0;top:0;height:2px;background:var(--si-ink);}
.si-left h4 {margin:0 0 10px!important;padding:0!important;font-size:1.1rem!important;font-weight:600;}
.si-left small {display:block;color:var(--si-dim);font-size:.84rem;margin-top:6px;}
.si-stage {position:relative;max-width:360px;width:100%;margin:0 auto;cursor:pointer;}
.si-stage::after {content:"";position:absolute;left:12%;right:12%;bottom:2%;height:26px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.35),transparent);z-index:-1;}
.si-right .si-chip {display:inline-flex;align-items:center;gap:9px;padding:9px 15px;border-radius:5px;background:var(--si-chip);font-size:.9rem;font-weight:500;margin-bottom:20px;}
.si-right h1 {margin:0 0 18px!important;padding:0!important;font-size:clamp(2.1rem,3.4vw,3rem)!important;line-height:1.08!important;font-weight:600!important;letter-spacing:-.03em!important;}
.si-right p {color:var(--si-muted);font-size:.95rem;line-height:1.7;margin:0 0 26px;max-width:380px;}
.si-strip {display:grid;grid-template-columns:1.6fr .55fr 1.2fr;border-top:1px solid var(--si-line);background:rgba(255,255,255,.05);}
.si-strip > div {padding:24px 32px;}
.si-strip h5,.si-strip b.si-k {display:block;font-size:.72rem;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--si-ink);margin:0 0 16px;}
.si-events {display:grid;grid-template-columns:repeat(2,1fr);column-gap:32px;}
.si-events b.si-k {grid-column:1/-1;}
.si-events p,.si-news p {margin:0 0 6px;font-size:.92rem;color:var(--si-ink);}
.si-events small,.si-news small {display:block;color:var(--si-dim);font-size:.84rem;line-height:1.55;}
.si-dots {grid-column:1/-1;letter-spacing:4px;color:var(--si-ink);margin-top:10px;font-size:.9rem;}
.si-tile {padding:0!important;background:linear-gradient(180deg,#D9DEE0,#C3CACD);display:grid;place-items:center;}
.si-tile svg {width:78%;height:auto;max-height:150px;}
.si-news a {display:inline-block;margin-top:12px;font-size:.86rem;color:var(--si-muted)!important;text-decoration:none!important;cursor:pointer;}
.si-news a:hover {color:var(--si-ink)!important;}

/* Section headings: /01 index with a hairline, like the hero collection index */
.si-section {margin:46px 0 18px;counter-increment:sisec;}
.si-section .si-sec-idx {display:flex;align-items:center;gap:14px;font-size:.92rem;color:var(--si-ink);}
.si-section .si-sec-idx::before {content:"/" counter(sisec,decimal-leading-zero);}
.si-section .si-sec-idx::after {content:"";flex:0 0 160px;height:2px;background:linear-gradient(90deg,var(--si-ink) 55%,var(--si-line-2) 55%);}
.si-section .si-ico {font-size:1rem;opacity:.9;}
.si-section h3 {margin:12px 0 0;padding:0;font-size:clamp(1.4rem,2.2vw,1.9rem);font-weight:600;line-height:1.15;}
.si-section p {margin:6px 0 0;color:var(--si-dim);font-size:.92rem;}

/* Live estimate strip */
.si-estimate {display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;padding:16px 20px;border-radius:var(--si-radius);margin:4px 0 14px;background:rgba(0,0,0,.12);border:1px solid var(--si-line-2);}
.si-estimate > span:first-child {font-size:.68rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--si-muted);}
.si-estimate b {font-size:1.5rem;font-weight:500;color:var(--si-ink);letter-spacing:-.02em;}
.si-estimate span {color:var(--si-muted);font-size:.88rem;}
.si-estimate .si-tag {padding:5px 11px;border-radius:5px;font-size:.76rem;font-weight:600;color:#26323A;background:var(--si-accent);}
.si-estimate .si-tag.si-new {background:var(--si-clay);}

/* Goal rings */
.si-rings {display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:8px 0 6px;}
.si-ring {display:flex;align-items:center;gap:16px;padding:18px;border-radius:var(--si-radius);background:var(--si-surface);border:1px solid var(--si-line);}
.si-ring-svg {position:relative;width:92px;height:92px;flex:none;}
.si-ring-svg svg {width:100%;height:100%;transform:rotate(-90deg);}
.si-ring-svg b {position:absolute;inset:0;display:grid;place-items:center;font-size:1.15rem;font-weight:500;color:var(--si-ink);}
.si-ring-txt strong {display:block;color:var(--si-ink);font-size:1rem;font-weight:600;}
.si-ring-txt span {color:var(--si-muted);font-size:.86rem;line-height:1.5;}
.si-ring-txt em {display:inline-block;margin-top:6px;font-style:normal;font-size:.74rem;font-weight:600;padding:4px 10px;border-radius:5px;}
.si-ok {background:var(--si-leaf-soft);color:var(--si-ink);}
.si-over {background:rgba(229,154,134,.22);color:var(--si-ink);}

/* Equivalents, alternatives, medals, wishlist: flat tiles */
.si-equiv,.si-alts {display:grid;grid-template-columns:repeat(3,1fr);gap:14px;}
.si-equiv div,.si-alt,.si-medal,.si-points div,.si-wish,.si-tip,.si-story,.si-level {background:var(--si-surface);border:1px solid var(--si-line);border-radius:var(--si-radius);}
.si-equiv div {position:relative;overflow:hidden;padding:24px;min-height:150px;color:var(--si-ink);}
.si-equiv i {position:absolute;right:18px;top:18px;font-size:1.7rem;font-style:normal;opacity:.8;}
.si-equiv b {position:relative;display:block;font-size:2.4rem;font-weight:500;letter-spacing:-.03em;margin-top:26px;}
.si-equiv span {position:relative;font-size:.88rem;color:var(--si-muted);}
.si-alt {padding:22px;transition:transform .5s var(--si-ease),background .3s ease;}
.si-alt:hover {transform:translateY(-6px);background:rgba(255,255,255,.08);}
.si-alt .si-num {font-size:.9rem;color:var(--si-ink);margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid var(--si-line-2);}
.si-alt .si-num::before {content:"/";}
.si-alt p {margin:0;color:var(--si-muted);line-height:1.6;}
.si-tip {position:relative;padding:22px 24px;}
.si-tip small {font-weight:600;letter-spacing:.22em;font-size:.68rem;color:var(--si-ink);}
.si-tip p {margin:12px 0 0;font-size:1.05rem;line-height:1.6;color:var(--si-muted);}
.si-story {display:flex;gap:16px;align-items:flex-start;padding:20px 24px;margin:6px 0 20px;}
.si-story span {font-size:1.3rem;}
.si-story p {margin:0;color:var(--si-ink);line-height:1.6;font-size:1.05rem;}
.si-story p b {font-size:.68rem;letter-spacing:.2em;text-transform:uppercase;color:var(--si-dim);display:block;margin-bottom:4px;font-weight:600;}
.st-key-badges [data-testid="stAlert"] {background:var(--si-leaf-soft);border:1px solid var(--si-line);}
.st-key-badges [data-testid="stAlert"] p {color:var(--si-ink);font-weight:600;}
.si-empty {text-align:center;padding:30px 18px;border-radius:var(--si-radius);border:1px dashed var(--si-line-2);color:var(--si-muted);}
.si-empty span {display:block;font-size:2rem;margin-bottom:8px;}

/* Python Turtle artwork, replayed stroke by stroke */
.si-turtle-row {display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:10px 0 12px;}
.si-turtle-art {margin:0;padding:12px;border-radius:var(--si-radius);background:linear-gradient(180deg,#34414A,#2B353C);border:1px solid var(--si-line);text-align:center;}
.si-turtle-art svg {width:100%;max-width:110px;height:auto;display:block;margin:0 auto;}
.si-turtle-art figcaption {font-size:.76rem;color:#A9B6BD;margin-top:8px;line-height:1.45;}
.si-turtle-art figcaption b {color:#EEF2F4;display:block;font-weight:600;}

/* Journey */
.si-level {position:relative;overflow:hidden;display:grid;grid-template-columns:auto 1fr;gap:26px;align-items:center;padding:30px;color:var(--si-ink);}
.si-level .si-big {width:190px;height:auto;padding:6px;border-radius:6px;background:radial-gradient(closest-side,rgba(255,255,255,.12),transparent);cursor:pointer;position:relative;}
.stApp ol.si-evo {width:100%;box-sizing:border-box;list-style:none;display:flex!important;flex-direction:row;align-items:stretch;gap:8px;margin:14px 0 0;padding:0;overflow-x:auto;}
.stApp .si-evo li {margin:0!important;flex:1 1 0;min-width:120px;text-align:center;padding:14px 10px 12px;border-radius:var(--si-radius);background:var(--si-surface);border:1px solid var(--si-line);transition:transform .4s var(--si-ease),background .3s;}
.si-evo li:hover {transform:translateY(-4px);}
.si-evo .si-evo-pip {width:86px;margin:0 auto 6px;}
.si-evo b {display:block;font-size:.88rem;font-weight:600;color:var(--si-ink);}
.si-evo small {color:var(--si-dim);font-size:.74rem;}
.si-evo li.si-here {background:rgba(255,255,255,.10);box-shadow:inset 0 0 0 1px var(--si-accent);}
.si-evo li.si-next .si-evo-pip {filter:grayscale(.85) opacity(.45);}
.si-evo-arrow {align-self:center;font-style:normal;color:var(--si-dim);}
.si-level h2 {color:var(--si-ink);margin:2px 0;font-size:clamp(1.8rem,3vw,2.4rem);font-weight:600;}
.si-level p {margin:4px 0 0;color:var(--si-muted);}
.si-level > div > p:first-child {font-size:.72rem;letter-spacing:.2em;color:var(--si-dim);}
.si-bar {height:2px;background:var(--si-line-2);margin-top:18px;position:relative;}
.si-bar i {display:block;height:4px;margin-top:-1px;background:var(--si-ink);}
.si-path {display:flex;gap:8px;flex-wrap:wrap;margin-top:16px;}
.si-path span {padding:6px 12px;border-radius:5px;font-size:.78rem;font-weight:500;background:var(--si-chip);color:var(--si-muted);}
.si-path span.si-here {background:var(--si-ink);color:var(--si-solid);}
.si-grid {display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px;}
.si-medal {padding:20px;text-align:center;transition:transform .5s var(--si-ease),background .3s ease;}
.si-medal:hover {transform:translateY(-6px);background:rgba(255,255,255,.08);}
.si-medal span {display:grid;place-items:center;margin:0 auto 12px;width:60px;height:60px;border-radius:6px;font-size:1.7rem;background:var(--si-chip);}
.si-medal.si-got span {background:var(--si-leaf-soft);box-shadow:inset 0 0 0 1px var(--si-accent);}
.si-medal b {display:block;color:var(--si-ink);font-weight:600;font-size:1rem;}
.si-medal small {color:var(--si-muted);line-height:1.45;display:block;margin-top:4px;}
.si-medal em {display:inline-block;margin-top:12px;font-style:normal;font-size:.72rem;font-weight:600;padding:4px 10px;border-radius:5px;}
.si-medal.si-locked {opacity:.55;}
.si-points {display:grid;grid-template-columns:repeat(4,1fr);gap:12px;}
.si-points div {padding:18px;}
.si-points b {display:block;font-size:2rem;color:var(--si-ink);font-weight:500;}
.si-points small {color:var(--si-muted);}
.si-wish {display:flex;gap:16px;align-items:center;padding:16px 20px;margin-bottom:8px;transition:background .3s ease,transform .5s var(--si-ease);}
.si-wish:hover {background:rgba(255,255,255,.08);transform:translateX(4px);}
.si-wish .si-wi {font-size:1.5rem;width:52px;height:52px;border-radius:6px;display:grid;place-items:center;background:var(--si-chip);flex:none;}
.si-wish b {color:var(--si-ink);font-size:1.05rem;font-weight:600;}
.si-wish p {margin:2px 0 6px;color:var(--si-muted);font-size:.86rem;}
.si-wish .si-days {margin-left:auto;text-align:right;}
.si-wish .si-days strong {display:block;font-size:1.8rem;font-weight:500;color:var(--si-ink);line-height:1;}
.si-wish .si-days small {color:var(--si-dim);font-size:.62rem;letter-spacing:.16em;text-transform:uppercase;}
.si-ready,.si-cool {font-size:.74rem;font-weight:600;padding:4px 10px;border-radius:5px;color:var(--si-ink);}
.si-ready {background:var(--si-leaf-soft);} .si-cool {background:var(--si-chip);}

/* Sign-in cover */
.si-eyebrow,.si-brand .si-eyebrow {display:inline-flex;align-items:center;gap:8px;font-size:.88rem;font-weight:500;color:var(--si-ink);margin-bottom:16px;padding:8px 14px;border-radius:5px;background:var(--si-chip);}
.si-brand {border-radius:4px;color:var(--si-ink);min-height:620px;position:relative;overflow:hidden;margin:0 10px 22px 0;isolation:isolate;border:1px solid var(--si-line);
  display:flex;flex-direction:column;justify-content:space-between;background:radial-gradient(55% 45% at 50% 42%,rgba(255,255,255,.13),transparent 70%),linear-gradient(180deg,var(--si-bg-1),var(--si-bg-2));
  box-shadow:0 60px 120px -60px rgba(0,0,0,.6);}
.si-brand > div {padding:26px 34px;}
.si-brand .si-wordmark {display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:1.7rem;font-weight:500;letter-spacing:-.03em;}
.si-brand .si-wordmark small {font-size:.66rem;letter-spacing:.2em;color:var(--si-dim);}
.si-brand-turtle {width:min(78%,320px);margin:0 auto;padding:0!important;filter:drop-shadow(0 30px 30px rgba(0,0,0,.3));}
.si-brand h2 {color:var(--si-ink);font-weight:600;font-size:clamp(2.1rem,3.4vw,3rem);line-height:1.06;margin:0 0 14px;letter-spacing:-.035em;}
.si-brand h2 em {font-style:normal;color:var(--si-muted);}
.si-brand p {color:var(--si-muted);font-size:.98rem;line-height:1.7;max-width:440px;}
.si-feats {display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--si-line);margin:18px -34px -26px;background:rgba(255,255,255,.04);}
.si-feats span {padding:16px 18px;font-size:.82rem;color:var(--si-muted);border-right:1px solid var(--si-line);}
.si-feats span:last-child {border-right:0;}
.si-auth-note {font-size:.84rem;color:var(--si-dim);padding-top:12px;}

/* Scenery marker (the canvas layers themselves are added by the page script) */
.si-scenery {position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:0;}
.si-hero,.si-brand,.si-level,.si-section,.si-alts,.si-equiv,.si-grid,.si-rings,.si-points,.pip-inline {position:relative;z-index:1;}

/* Motion */
@media (prefers-reduced-motion:no-preference) {
  .stApp [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"],
  .stApp [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"],
  .stApp [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"] {animation:si-rise .9s var(--si-ease) backwards;}
  .stApp [data-testid="stElementContainer"]:has([data-testid="stDataFrame"]),.stApp [data-testid="stElementContainer"]:has([data-testid="stVegaLiteChart"]) {animation:none!important;}
  .stApp [data-testid="stVegaLiteChart"] {animation:si-fade 1.2s var(--si-ease) backwards .15s;}
  .stApp [data-testid="stVerticalBlock"] > :nth-child(2) {animation-delay:.05s;} .stApp [data-testid="stVerticalBlock"] > :nth-child(3) {animation-delay:.1s;}
  .stApp [data-testid="stVerticalBlock"] > :nth-child(4) {animation-delay:.15s;} .stApp [data-testid="stVerticalBlock"] > :nth-child(n+5) {animation-delay:.2s;}
  .stApp [data-testid="stMetric"] {transition:transform .5s var(--si-ease),background .3s ease;}
  .stApp [data-testid="stMetric"]:hover {transform:translateY(-5px);background:rgba(255,255,255,.07);}
  .stApp [data-testid="stMetricValue"] {animation:si-pop .9s var(--si-ease) backwards .25s;}
  .si-stage .pip {animation:si-enter 1.4s var(--si-ease) backwards .2s;}
  .si-right > *,.si-left > * {animation:si-rise 1s var(--si-ease) backwards;}
  .si-right > :nth-child(2),.si-left > :nth-child(2) {animation-delay:.12s;} .si-right > :nth-child(3),.si-left > :nth-child(3) {animation-delay:.24s;}
  .si-right > :nth-child(4),.si-left > :nth-child(n+4) {animation-delay:.36s;}
  .si-idx-bar i,.si-bar i,.sh-growbar i {animation:si-grow 1.8s var(--si-ease) backwards .3s;transform-origin:left;}
  .si-ring-svg .si-arc {animation:si-draw 1.8s var(--si-ease) backwards .3s;}
  .si-count {animation:si-count 2s var(--si-ease);}
  .si-equiv div,.si-alt,.si-medal,.si-wish,.si-points div,.si-feats span,.si-strip > div {animation:si-rise .9s var(--si-ease) backwards;}
  .si-equiv div:nth-child(2),.si-alt:nth-child(2),.si-medal:nth-child(2),.si-points div:nth-child(2),.si-strip > div:nth-child(2) {animation-delay:.12s;}
  .si-equiv div:nth-child(3),.si-alt:nth-child(3),.si-medal:nth-child(3),.si-points div:nth-child(3),.si-strip > div:nth-child(3) {animation-delay:.24s;}
  .si-medal:nth-child(n+4),.si-points div:nth-child(4) {animation-delay:.36s;}
  .st-key-badges [data-testid="stAlert"] {animation:si-pop .8s var(--si-ease) backwards;}
  .si-turtle-art polyline {stroke-dasharray:1;animation:si-pen 2.6s var(--si-ease) backwards;animation-delay:calc(var(--i,0) * .22s);}
}
@keyframes si-rise {from {opacity:0;transform:translateY(24px);}}
@keyframes si-fade {from {opacity:0;}}
@keyframes si-enter {from {opacity:0;transform:translateY(40px) scale(.9);}}
@keyframes si-pop {from {opacity:0;transform:scale(.92);}}
@keyframes si-draw {from {stroke-dashoffset:var(--c);}}
@keyframes si-count {from {--si-n:0;}}
@keyframes si-grow {from {transform:scaleX(0);}}
@keyframes si-pen {from {stroke-dashoffset:1;}}
.si-count {--si-n:var(--to);counter-reset:si var(--si-n);}
.si-count::after {content:counter(si);}
.si-paused *,.si-paused *::before,.si-paused *::after {animation:none!important;}

/* Responsive */
@media (max-width:1100px) {
  .si-hero-body {grid-template-columns:1fr 1fr;} .si-left {display:none;} .si-pagebar .si-nav {gap:20px;} .si-top {gap:16px;padding:16px 20px;}
  .si-strip {grid-template-columns:1fr 1fr;} .si-tile {display:none!important;}
  .si-alts,.si-equiv {grid-template-columns:1fr 1fr;} .si-points {grid-template-columns:1fr 1fr;}
}
@media (max-width:760px) {
  .stApp {--si-rail:0px;}
  .stApp [data-testid="stMainBlockContainer"] {padding-top:4.5rem;padding-left:1rem;padding-right:1rem;}
  .stApp [data-testid="stHorizontalBlock"] {row-gap:1rem;}
  .si-top {padding:14px 16px;grid-template-columns:1fr auto;} .si-pagebar .si-nav {grid-column:1/-1;grid-row:2;overflow-x:auto;justify-content:flex-start;gap:18px;padding-bottom:6px;}
  .si-word {font-size:1.5rem;} .si-hero-body {grid-template-columns:1fr;padding:10px 20px 20px;min-height:0;text-align:center;}
  .si-right p {margin-left:auto;margin-right:auto;} .si-stage {max-width:240px;}
  .si-strip,.si-events {grid-template-columns:1fr;}
  .si-brand {min-height:420px;margin-right:0;} .si-brand > div {padding:22px;} .si-feats {display:none;}
  .si-alts,.si-equiv,.si-rings {grid-template-columns:1fr;} .si-level {grid-template-columns:1fr;text-align:center;}
  .si-level .si-big {margin:0 auto;}
  .stApp [data-testid="stMetric"] {min-height:104px;padding:16px 18px;}
}
</style>"""

DAY_CSS = """<style>
html,body {background:#D3E2E8;}
.stApp {--si-ink:#26323A;--si-muted:#4F616B;--si-dim:#6E808A;--si-line:rgba(38,50,58,.10);--si-line-2:rgba(38,50,58,.2);--si-surface:rgba(255,255,255,.5);--si-solid:#EEF4F6;
  --si-raise:#26323A;--si-raise-2:#34434C;--si-chip:rgba(38,50,58,.07);--si-accent:#5FB98A;--si-leaf-soft:rgba(95,185,138,.18);--si-bg-1:#E4EEF1;--si-bg-2:#CADCE3;}
.stApp [data-testid="stSidebar"] {background:rgba(226,236,240,.96);}
.stApp,.stApp [data-testid="stMarkdownContainer"],.stApp [data-testid="stWidgetLabel"],.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stText"],.stApp [data-testid="stExpander"] summary,.stApp [data-testid="stExpander"] summary p,.stApp [data-testid="stHeadingWithActionElements"],
.stApp [data-testid="stMetricLabel"] p,.stApp [data-testid="stMetricValue"] div,.stApp [data-testid="stRadio"] label,.stApp [data-testid="stCheckbox"] label,
.stApp [data-testid="stMarkdownContainer"] li,.stApp [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {color:var(--si-ink);}
.stApp input,.stApp textarea,.stApp [data-baseweb="select"] div,.stApp [data-baseweb="input"] input {color:var(--si-ink)!important;-webkit-text-fill-color:var(--si-ink);caret-color:var(--si-ink);}
.stApp input::placeholder,.stApp textarea::placeholder {color:var(--si-dim)!important;-webkit-text-fill-color:var(--si-dim);}
.stApp [data-testid="stNumberInput"] button {color:var(--si-ink);background:rgba(255,255,255,.5);}
.si-avatar {color:#F2F6F7;}
.stApp [data-testid="stMarkdownContainer"] a {color:#1F5F7A;}
.stApp [data-testid="stCaptionContainer"] p {color:var(--si-muted);}
.stApp [data-testid="stSlider"] div {color:var(--si-ink);}
.stApp [data-testid="stAlertContentSuccess"] p,.stApp [data-testid="stAlertContentWarning"] p,.stApp [data-testid="stAlertContentError"] p {color:var(--si-ink)!important;}
.si-cta,.si-btn,.stApp [data-testid="stBaseButton-secondary"],.stApp [data-testid="stBaseButton-secondaryFormSubmit"] {color:#F2F6F7!important;}
.stApp [data-testid="stBaseButton-secondary"] p,.stApp [data-testid="stBaseButton-secondaryFormSubmit"] p {color:#F2F6F7;}
.stApp [data-testid="stBaseButton-primary"],.stApp [data-testid="stBaseButton-primaryFormSubmit"] {background:#26323A;}
.stApp [data-testid="stBaseButton-primary"] p,.stApp [data-testid="stBaseButton-primaryFormSubmit"] p {color:#F2F6F7;}
.stApp [data-testid="stBaseButton-primary"]:hover,.stApp [data-testid="stBaseButton-primaryFormSubmit"]:hover {background:#3A4952;}
.stApp [data-baseweb="input"],.stApp [data-baseweb="select"] > div,.stApp [data-baseweb="textarea"],.stApp [data-baseweb="base-input"] {background:rgba(255,255,255,.6);}
.si-hero,.si-brand {background:radial-gradient(48% 58% at 50% 52%,rgba(255,255,255,.55),transparent 70%),linear-gradient(180deg,var(--si-bg-1),var(--si-bg-2));box-shadow:0 60px 120px -60px rgba(38,50,58,.45);}
</style>"""

NIGHT_CSS = """<style>
html,body {background:#141619;}
.stApp {--si-ink:#F0F2F3;--si-muted:#A8AFB5;--si-dim:#7D858C;--si-line:rgba(255,255,255,.07);--si-line-2:rgba(255,255,255,.14);--si-surface:rgba(255,255,255,.035);--si-solid:#17191C;
  --si-raise:#2A2E33;--si-raise-2:#353A40;--si-chip:rgba(255,255,255,.06);--si-accent:#3FE0D0;--si-leaf-soft:rgba(63,224,208,.14);--si-bg-1:#24272B;--si-bg-2:#16181B;}
.stApp [data-testid="stSidebar"] {background:rgba(20,22,25,.97);}
.si-hero,.si-brand {background:radial-gradient(48% 58% at 50% 52%,rgba(63,224,208,.12),transparent 70%),linear-gradient(180deg,var(--si-bg-1),var(--si-bg-2));}
.stApp [data-testid="stBaseButton-primary"],.stApp [data-testid="stBaseButton-primaryFormSubmit"] {background:#3FE0D0;}
.stApp [data-testid="stBaseButton-primary"] p,.stApp [data-testid="stBaseButton-primaryFormSubmit"] p {color:#0E1A19;}
</style>"""

# Earth: the brief's earthy palette - forest green canvas, wheat-beige text, soil-brown buttons and leaf-green accents.
EARTH_CSS = """<style>
html,body {background:#36412F;}
.stApp {--si-ink:#F3EEDF;--si-muted:#D2C8B0;--si-dim:#ABA38B;--si-line:rgba(243,238,223,.09);--si-line-2:rgba(243,238,223,.18);--si-surface:rgba(243,238,223,.05);--si-solid:#36412F;
  --si-raise:#5B6B4C;--si-raise-2:#6A7A59;--si-chip:rgba(243,238,223,.07);--si-accent:#A8D5A2;--si-leaf-soft:rgba(168,213,162,.16);--si-moss:#A8D5A2;--si-amber:#E2C275;--si-clay:#D9946F;
  --si-bg-1:#4E5D40;--si-bg-2:#36412F;--si-bg-3:#2A3325;}
.stApp [data-testid="stSidebar"] {background:rgba(42,51,37,.97);}
.si-hero,.si-brand {background:radial-gradient(48% 58% at 50% 52%,rgba(247,212,107,.13),transparent 70%),linear-gradient(180deg,var(--si-bg-1),var(--si-bg-2));}
.stApp [data-testid="stBaseButton-primary"],.stApp [data-testid="stBaseButton-primaryFormSubmit"] {background:#C8A96B;}
.stApp [data-testid="stBaseButton-primary"] p,.stApp [data-testid="stBaseButton-primaryFormSubmit"] p {color:#2B2418;}
.stApp [data-testid="stBaseButton-primary"]:hover,.stApp [data-testid="stBaseButton-primaryFormSubmit"]:hover {background:#D6BA80;}
::selection {background:#C8A96B;color:#2B2418;}
.pip-launcher {background:#5B6B4C;} .pip-launcher:hover {background:#6A7A59;} .pip-launcher .pip-dot {border-color:#36412F;}
.pip-pop {background:rgba(54,65,47,.97);} .pip-actions button {background:#5B6B4C;color:#F3EEDF;} .pip-actions button:hover {background:#6A7A59;}
.pip-center {background:linear-gradient(180deg,#5B6B4C,#45533A);}
.pip-overlay {background:radial-gradient(60% 60% at 50% 45%,rgba(91,107,76,.55),rgba(30,36,26,.86));}
</style>"""

CONTRAST_CSS = """<style>
html,body {background:#000!important;}
.stApp {--si-ink:#FFFFFF;--si-muted:#FFFFFF;--si-dim:#FFFFFF;--si-line:#FFFFFF;--si-line-2:#FFFFFF;--si-surface:#000000;--si-solid:#000000;--si-raise:#000;--si-raise-2:#222;
  --si-chip:#000;--si-accent:#FFD400;--si-leaf-soft:#000;--si-amber:#FFD400;--si-moss:#FFD400;--si-clay:#FFD400;--si-bg-1:#000;--si-bg-2:#000;--si-shadow:none;background:#000!important;color:#FFF;}
.si-hero,.si-brand,.si-level,.si-equiv div,.si-tip,.pip-inline,.si-turtle-art,.si-alt,.si-strip,.si-cta,.si-btn {background:#000!important;box-shadow:none!important;border:2px solid #FFF!important;}
.si-tile {background:#000!important;}
.stApp [data-testid="stBaseButton-primary"],.stApp [data-testid="stBaseButton-primaryFormSubmit"] {background:#FFD400;}
.stApp [data-testid="stBaseButton-primary"] p,.stApp [data-testid="stBaseButton-primaryFormSubmit"] p {color:#000;}
#si-bg,#si-dust,#si-spot,#si-rings,#si-grain {display:none!important;}
.stApp *,.stApp *::before,.stApp *::after {animation:none!important;backdrop-filter:none!important;}
</style>"""


def apply_styles(high_contrast=False):
    """Apply the base design plus the selected theme or high-contrast overrides."""
    theme = theme_name()
    st.markdown(BASE_CSS, unsafe_allow_html=True)
    pet_ui.apply_css()
    if high_contrast:
        st.markdown(CONTRAST_CSS, unsafe_allow_html=True)
    elif theme == "Night":
        st.markdown(NIGHT_CSS, unsafe_allow_html=True)
    elif theme == "Day":
        st.markdown(DAY_CSS, unsafe_allow_html=True)
    elif theme == "Earth":
        st.markdown(EARTH_CSS, unsafe_allow_html=True)
    if high_contrast:
        st.markdown('<style>.si-scenery {display:none;}</style>', unsafe_allow_html=True)


# Runs in the Streamlit page's own window (injected once as a <script> element), so its timers survive reruns.
FX_CORE = r"""
(function(){
  const P = window, D = document;
  if (P.__shopFX) { P.__shopFX.refresh && P.__shopFX.refresh(); return; }
  P.__shopFX = { version: 3 };
  const reduce = P.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const touch = P.matchMedia('(pointer: coarse)').matches;
  const SCENES = {
    slate: {a:'#56666E', b:'#3E4B53', c:'#33404A', dust:'226,234,238', ring:'255,255,255', spot:'255,255,255'},
    day:   {a:'#E6EFF2', b:'#CFE0E6', c:'#BED3DB', dust:'38,50,58',   ring:'255,255,255', spot:'255,255,255'},
    night: {a:'#23262A', b:'#17191C', c:'#101113', dust:'63,224,208', ring:'63,224,208', spot:'63,224,208'},
    earth: {a:'#4E5D40', b:'#36412F', c:'#2A3325', dust:'236,224,196', ring:'214,190,140', spot:'247,212,107'},
  };
  const css = D.createElement('style');
  css.textContent = `
    #si-bg{position:fixed;inset:0;z-index:0;pointer-events:none;transition:background 1s;
      background:radial-gradient(70% 60% at 55% 40%,var(--a),var(--b) 55%,var(--c) 100%)}
    #si-rings{position:fixed;z-index:0;pointer-events:none;left:-260px;top:-260px;width:760px;height:760px;opacity:.5;
      transform:translate(var(--rx,0px),var(--ry,0px))}
    #si-rings circle{fill:none;stroke:rgba(var(--ring),.22);stroke-width:1}
    #si-spot{position:fixed;z-index:1;pointer-events:none;width:640px;height:640px;left:0;top:0;border-radius:50%;
      transform:translate(calc(var(--mx,-999px) - 50%),calc(var(--my,-999px) - 50%));background:radial-gradient(circle,rgba(var(--spot),.07),transparent 65%)}
    #si-dust{position:fixed;inset:0;z-index:1;pointer-events:none}
    #si-grain{position:fixed;inset:-50%;z-index:1;pointer-events:none;opacity:.05;mix-blend-mode:overlay;
      background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
    #si-rail{position:fixed;left:0;top:0;bottom:0;width:84px;z-index:999;display:flex;flex-direction:column;align-items:center;justify-content:space-between;
      background:rgba(0,0,0,.08);border-right:1px solid rgba(var(--ring),.08);font-family:'DM Sans',system-ui,sans-serif;transition:transform .4s cubic-bezier(.16,1,.3,1)}
    #si-rail .menu{width:84px;height:84px;display:grid;place-items:center;border:0;cursor:pointer;background:rgba(var(--ring),.06);color:inherit}
    #si-rail .menu:hover{background:rgba(var(--ring),.12)}
    #si-rail .menu i{display:block;height:2px;background:var(--ink);border-radius:2px;margin:5px 0}
    #si-rail .menu i:nth-child(1){width:24px} #si-rail .menu i:nth-child(2){width:24px} #si-rail .menu i:nth-child(3){width:14px;margin-left:10px}
    #si-rail nav{display:flex;flex-direction:column;gap:34px;margin-bottom:46px}
    #si-rail nav button{writing-mode:vertical-rl;transform:rotate(180deg);border:0;background:none;cursor:pointer;color:var(--muted);font:500 .82rem 'DM Sans',sans-serif;letter-spacing:.04em;padding:6px 4px}
    #si-rail nav button:hover{color:var(--ink)}
    #si-rail button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
    body:has([data-testid="stSidebar"][aria-expanded="true"]) #si-rail{transform:translateX(-100%)}
    @media (max-width:760px){#si-rail{display:none}}
    @media (prefers-reduced-motion:no-preference){#si-rings{animation:siring 16s ease-in-out infinite alternate}}
    html[data-si-paused="1"] #si-rings{animation:none}
    @keyframes siring{from{scale:1}to{scale:1.06}}`;
  D.head.appendChild(css);
  const bg = D.createElement('div'); bg.id = 'si-bg';
  const rings = D.createElementNS('http://www.w3.org/2000/svg', 'svg'); rings.id = 'si-rings'; rings.setAttribute('viewBox', '0 0 760 760');
  rings.innerHTML = [120, 190, 260, 330, 380].map(r => `<circle cx="380" cy="380" r="${r}"/>`).join('');
  const cv = D.createElement('canvas'); cv.id = 'si-dust';
  const spot = D.createElement('div'); spot.id = 'si-spot';
  const grain = D.createElement('div'); grain.id = 'si-grain';
  const rail = D.createElement('aside'); rail.id = 'si-rail'; rail.setAttribute('aria-label', 'Quick menu');
  rail.innerHTML = `<button type="button" class="menu" data-act="menu" aria-label="Open the settings menu"><span><i></i><i></i><i></i></span></button>
    <nav><button type="button" data-act="pip" aria-label="Open Pip the plant pal">Pip</button><button type="button" data-tab="Insights">Insights</button><button type="button" data-act="menu">Goals</button></nav>`;
  [rail, grain, spot, cv, rings, bg].forEach(el => D.body.prepend(el));
  const htmlEl = D.documentElement;

  function openSidebar(){
    const btn = D.querySelector('[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"] button, [data-testid="collapsedControl"] button');
    if (btn) btn.click();
  }
  function goTab(name, stay){
    const tab = [...D.querySelectorAll('[role="tab"]')].find(t => t.textContent.includes(name));
    if (!tab) return; tab.click();
    [80, 350, 900].forEach(ms => setTimeout(()=>P.dispatchEvent(new Event('resize')), ms));  /* tables and charts re-measure once visible */
    const bar = D.querySelector('.si-pagebar'); if (!stay && bar) bar.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'start'});
  }
  D.addEventListener('keydown', e => { if (e.key !== 'Enter' && e.key !== ' ') return;
    const t = e.target.closest && e.target.closest('.si-nav a,.si-cta,.si-btn,.si-news a'); if (t) { e.preventDefault(); t.click(); } });
  D.addEventListener('click', e => {
    const t = e.target.closest && e.target.closest('[data-si-tab],[data-tab],[data-act],[data-si-jump]'); if (!t) return;
    if (t.closest('#pip-root, .pip-overlay')) return;
    const jump = name => { const el = D.querySelector('.st-key-' + name); if (el) el.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'center'}); };
    const tab = t.dataset.siTab || t.dataset.tab;
    if (tab) { e.preventDefault(); if (t.dataset.siJump) { goTab(tab, true); setTimeout(()=>jump(t.dataset.siJump), 300); } else goTab(tab); return; }
    if (t.dataset.siJump) { e.preventDefault(); jump(t.dataset.siJump); return; }
    if (t.dataset.act === 'menu') openSidebar();
    if (t.dataset.act === 'pip') { const l = D.querySelector('.pip-launcher'); if (l) l.click(); }
  });

  let scene = SCENES.slate, paused = false;
  function applyScene(){
    const m = D.querySelector('.si-scenery'); const name = m ? (m.classList.contains('si-night') ? 'night' : m.classList.contains('si-day') ? 'day' : m.classList.contains('si-earth') ? 'earth' : 'slate') : 'slate';
    paused = !!(m && m.classList.contains('si-paused')); htmlEl.dataset.siPaused = paused ? '1' : '0';
    scene = SCENES[name];
    [bg, rings, spot, rail].forEach(el => { el.style.setProperty('--a', scene.a); el.style.setProperty('--b', scene.b); el.style.setProperty('--c', scene.c);
      el.style.setProperty('--ring', scene.ring); el.style.setProperty('--spot', scene.spot); });
    rail.style.setProperty('--ink', name === 'day' ? '#26323A' : '#EEF2F4'); rail.style.setProperty('--muted', name === 'day' ? '#4F616B' : '#A9B6BD');
    D.body.style.background = scene.b;
    const hidden = m && getComputedStyle(m).display === 'none';
    [bg, rings, cv, spot, grain].forEach(el => el.style.display = hidden ? 'none' : '');
    const active = D.querySelector('[role="tab"][aria-selected="true"]'); const label = active ? active.textContent : '';
    D.querySelectorAll('.si-nav a').forEach(a => a.classList.toggle('on', !!label && label.includes(a.dataset.siTab)));
  }

  /* dust: slow motes drifting upward, nudged away by the pointer; taps send out a ring */
  const ctx = cv.getContext('2d'); let W = 0, H = 0; const dpr = Math.min(P.devicePixelRatio || 1, 1.75);
  function size(){ W = P.innerWidth; H = P.innerHeight; cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px'; ctx.setTransform(dpr,0,0,dpr,0,0); }
  size(); P.addEventListener('resize', size);
  const N = touch ? 40 : 90, motes = [], waves = [];
  for (let i = 0; i < N; i++) motes.push({x: Math.random() * W, y: Math.random() * H, r: .6 + Math.random() * 1.8, vy: -(.05 + Math.random() * .18), vx: (Math.random() - .5) * .08, t: Math.random() * 6.3});
  let mx = -999, my = -999, sx = 0, sy = 0;
  P.addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; spot.style.setProperty('--mx', mx + 'px'); spot.style.setProperty('--my', my + 'px'); }, {passive:true});
  D.addEventListener('pointerdown', e => { if (paused || reduce) return; const el = e.target;
    if (el.closest && el.closest('button,input,textarea,select,a,[role="tab"],[data-baseweb],#pip-root,.pip-overlay,#si-rail')) return;
    waves.push({x: e.clientX, y: e.clientY, r: 4, a: .5}, {x: e.clientX, y: e.clientY, r: -18, a: .35}); }, {passive:true});
  function frame(){
    ctx.clearRect(0, 0, W, H);
    for (const p of motes) {
      if (!paused && !reduce) { p.x += p.vx; p.y += p.vy; p.t += .015;
        const dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy; if (d2 < 14000) { const d = Math.sqrt(d2) || 1, f = (14000 - d2) / 14000 * 1.6; p.x += dx / d * f; p.y += dy / d * f; }
        if (p.y < -10) { p.y = H + 10; p.x = Math.random() * W; } if (p.x < -10) p.x = W + 10; if (p.x > W + 10) p.x = -10; }
      const a = .18 + .22 * Math.sin(p.t); ctx.fillStyle = `rgba(${scene.dust},${Math.max(.05, a)})`; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill(); }
    for (let i = waves.length - 1; i >= 0; i--) { const w = waves[i]; w.r += 2.4; w.a -= .008;
      if (w.a <= 0) { waves.splice(i, 1); continue; } if (w.r > 0) { ctx.strokeStyle = `rgba(${scene.ring},${w.a})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(w.x, w.y, w.r, 0, 6.283); ctx.stroke(); } }
    sx += ((mx < 0 ? 0 : mx / W - .5) - sx) * .04; sy += ((my < 0 ? 0 : my / H - .5) - sy) * .04;
    rings.style.setProperty('--rx', (sx * 30).toFixed(1) + 'px'); rings.style.setProperty('--ry', (sy * 30).toFixed(1) + 'px');
    if (!D.hidden) P.requestAnimationFrame(frame); else P.__siSleeping = true;
  }
  D.addEventListener('visibilitychange', ()=>{ if (!D.hidden && P.__siSleeping) { P.__siSleeping = false; P.requestAnimationFrame(frame); } });
  applyScene(); P.requestAnimationFrame(frame);

  /* gentle 3D tilt on tiles */
  const TILT = '.si-alt,.si-medal,.si-equiv div,[data-testid="stMetric"],.si-turtle-art,.si-stage';
  if (!touch && !reduce) D.addEventListener('pointermove', e=>{
    const c = e.target.closest && e.target.closest(TILT);
    D.querySelectorAll('[data-si-t]').forEach(t=>{ if(t!==c){ t.removeAttribute('data-si-t'); t.style.transform=''; } });
    if (!c || paused) return; const r=c.getBoundingClientRect(); const x=(e.clientX-r.left)/r.width-.5, y=(e.clientY-r.top)/r.height-.5;
    c.dataset.siT=1; c.style.transform=`perspective(900px) rotateY(${x*6}deg) rotateX(${-y*6}deg)`; }, {passive:true});

  P.__shopFX.refresh = applyScene;
  P.setInterval(()=>{ try { applyScene(); } catch (e) {} }, 600);
  new P.MutationObserver(()=>{ clearTimeout(P.__siT); P.__siT=setTimeout(applyScene,60); }).observe(D.body,{childList:true,subtree:true});
})();
"""

# The helper iframe only hides itself and injects FX_CORE into the page once; it keeps no timers of its own.
FX_JS = """<script>
(function(){
  try { const fe = window.frameElement; if (fe) fe.style.cssText = 'position:fixed;width:0;height:0;border:0;opacity:0;pointer-events:none'; } catch (e) {}
  const P = window.parent, D = P.document;
  if (P.__shopFX) { try { P.__shopFX.refresh && P.__shopFX.refresh(); } catch (e) {} return; }
  const s = D.createElement('script'); s.id = 'shopimpact-fx-core'; s.textContent = __CORE__; D.head.appendChild(s);
})();
</script>""".replace("__CORE__", json.dumps(FX_CORE).replace("</", "<\\/"))


def _inject_fx():
    """Spotlight, rings, dust, the left rail and tilt: injected once into the page, so they keep running across reruns."""
    with st.container(key="fxloader", height=1, border=False):
        components.html(FX_JS, height=0)
    st.markdown("<style>.st-key-fxloader{position:absolute!important;width:0;height:0;overflow:hidden;opacity:0;pointer-events:none}</style>",
                unsafe_allow_html=True)


def html(markup):
    """Render app-generated HTML markup through Streamlit's markdown renderer."""
    st.markdown(markup, unsafe_allow_html=True)


TURTLE_ART = {
    "leaf": "A Turtle leaf for a reuse, repair or reusable choice",
    "badge": "A Turtle rosette for every badge you earn",
}


def turtle_art_markup(name, caption=""):
    """Embed Python-Turtle-generated SVG and replay its pen strokes in order."""
    path = ROOT / "assets/turtle" / f"{name}.svg"
    if not path.exists():
        return ""
    svg = path.read_text(encoding="utf-8")
    counter = iter(range(1000))
    svg = re.sub(r"<polyline ", lambda _: f'<polyline pathLength="1" style="--i:{next(counter)}" ', svg)
    title = escape(TURTLE_ART.get(name, "Turtle artwork"))
    note = f"<br>{escape(caption)}" if caption else ""
    return f'<figure class="si-turtle-art">{svg}<figcaption><b>{title}</b>Drawn by Python Turtle{note}</figcaption></figure>'


def turtle_gallery(items):
    """Show earned Turtle drawings side by side as compact tiles; each replays its Turtle pen path."""
    tiles = "".join(turtle_art_markup(name, caption) for name, caption in items)
    if tiles:
        html(f'<div class="si-turtle-row">{tiles}</div>')


def turtle_art(name, caption=""):
    """Show one Turtle drawing; the browser replays the Turtle pen path as an animation."""
    markup = turtle_art_markup(name, caption)
    if markup:
        html(markup)
    else:
        st.info("Run tools/draw_rewards.py to generate the Turtle artwork.")


def wordmark():
    """The ShopImpact wordmark, with one softened letter like a studio logotype."""
    return 'Sh<span>o</span>pImpact.'


def sidebar_brand(username, level):
    """Render the account identity and current eco level in the sidebar."""
    initial = escape((username or "?")[:1].upper())
    html(f"""<div class="si-side-brand"><b>{wordmark()}</b><small>Settings</small></div>
    <div class="si-user"><div class="si-avatar" aria-hidden="true">{initial}</div>
    <div><b>{escape(username)}</b><small>{level['icon']} Level {level['number']} · {escape(level['name'])}</small></div></div>""")


def _arc(progress, size, stroke, gradient_id, colors):
    """Build an SVG progress ring, clamping displayed progress between zero and one."""
    radius = (size - stroke) / 2
    circumference = 2 * 3.14159265 * radius
    offset = circumference * (1 - max(0.0, min(progress, 1.0)))
    stops = "".join(f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(colors))
    return (f'<svg viewBox="0 0 {size} {size}" aria-hidden="true"><defs><linearGradient id="{gradient_id}" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient></defs>'
            f'<circle class="si-track" cx="{size / 2}" cy="{size / 2}" r="{radius}" fill="none" stroke="rgba(127,140,148,.25)" stroke-width="{stroke}"/>'
            f'<circle class="si-arc" cx="{size / 2}" cy="{size / 2}" r="{radius}" fill="none" stroke="url(#{gradient_id})" stroke-width="{stroke}" '
            f'stroke-linecap="round" style="--c:{circumference:.1f};stroke-dasharray:{circumference:.1f};stroke-dashoffset:{offset:.1f}"/></svg>')


def hero(username, level, streak, skips, month_label, pet_markup, month, tip):
    """Studio-style cover: top bar and nav, the month index, Pip centre stage, a call to action and a this-month/tip strip.

    month is a dict with spend, co2, budget, goal and count for the dashboard month.
    """
    spend_share = month["spend"] / month["budget"] if month["budget"] else 0
    co2_share = month["co2"] / month["goal"] if month["goal"] else 0
    leaf = (ROOT / "assets/turtle/leaf.svg")
    tile = leaf.read_text(encoding="utf-8") if leaf.exists() else ""
    nxt = f"{level['to_next']} points to {escape(level['next_name'])}" if level["next_name"] else "Top level reached"
    html(f"""<section class="si-hero" aria-label="ShopImpact overview for {escape(month_label)}">
<div class="si-hero-body">
<div class="si-left">
<p class="si-idx">/{level['number']:02d}</p><div class="si-idx-bar" aria-hidden="true"><i style="width:{max(level['progress'], 0.04) * 100:.0f}%"></i></div>
<h4>{escape(month_label)} overview</h4>
<small>Level {level['number']} · {escape(level['name'])} — {nxt}</small>
<small><b class="si-count" style="--to:{level['points']}"></b> eco points</small>
<small><b class="si-count" style="--to:{streak}"></b>-month reuse streak · <b class="si-count" style="--to:{skips}"></b> mindful skips</small>
</div>
<div class="si-stage pip-stagebox" title="Tap Pip for a tip">{pet_markup}<div class="pip-inline-bubble" role="status" aria-live="polite"></div></div>
<div class="si-right">
<span class="si-chip">🌱 Welcome back, {escape(username)}</span>
<h1>Shop mindful,<br>grow greener</h1>
<p>Log what you buy, see a live CO₂e estimate, pause before impulse buys, and help Pip grow by staying inside your goals.</p>
<a class="si-btn" data-si-jump="card_add" role="button">Start this month</a>
</div></div>
<footer class="si-strip">
<div class="si-events"><b class="si-k">This month</b>
<div><p>Spending · INR {month['spend']:,.0f}</p><small>{spend_share:.0%} of your INR {month['budget']:,.0f} goal · {month['count']} purchase{'s' if month['count'] != 1 else ''}</small></div>
<div><p>Estimated CO₂e · {month['co2']:,.1f} kg</p><small>{co2_share:.0%} of your {month['goal']:,.0f} kg goal</small></div>
<span class="si-dots" aria-hidden="true">•••</span></div>
<div class="si-tile" aria-hidden="true">{tile}</div>
<div class="si-news"><b class="si-k">Tip of the day</b><p>A small idea from Pip</p><small>{escape(tip)}</small>
<a data-si-tab="How it works">How estimates work…</a></div>
</footer>
</section>""")


def page_bar():
    """The page switcher that replaces Streamlit's tab strip: the wordmark and an underline nav.

    Each link clicks the matching (visually hidden) Streamlit tab, so tab state and reruns work as before.
    """
    links = "".join(f'<a role="button" tabindex="0" data-si-tab="{escape(match)}" class="{"on" if short == "Dashboard" else ""}">{escape(short)}</a>'
                    for short, match in NAV)
    html(f"""<header class="si-top si-pagebar"><div class="si-word">{wordmark()}</div>
<nav class="si-nav" aria-label="Pages">{links}</nav></header>""")


def section(icon, title, subtitle=""):
    """Render a consistent /01-style section heading, escaping user-visible text."""
    sub = f"<p>{escape(subtitle)}</p>" if subtitle else ""
    html(f'<div class="si-section"><div class="si-sec-idx"><span class="si-ico" aria-hidden="true">{icon}</span></div><h3>{escape(title)}</h3>{sub}</div>')


def estimate_pill(kg, factor, category, lower, equivalent):
    """Show the live estimate, category factor, choice type, and everyday equivalent."""
    tag = '<span class="si-tag">♻️ Reuse / repair choice</span>' if lower else '<span class="si-tag si-new">🛍️ New purchase</span>'
    html(f"""<div class="si-estimate" role="status"><span>Live preview</span><b>{kg:,.2f} kg CO₂e</b>{tag}
<span>{CATEGORY_ICONS.get(category, '🛒')} reference factor {factor:.6f} per INR · ≈ {equivalent['value']:,} {escape(equivalent['label'])}</span></div>""")


def goal_rings(items):
    """Render spending and impact goal rings with a distinct over-goal state."""
    cards = []
    for index, (icon, label, used, goal, unit) in enumerate(items):
        share = used / goal if goal else 0
        over = share > 1
        colors = ["#E8C872", "#E59A86"] if over else (["#9FD8B4", "#DCE6EA"] if index == 0 else ["#8FCFD6", "#B4A7E6"])
        ring = _arc(share, 92, 6, f"si-ring-{index}", colors)
        status = '<em class="si-over">Above goal</em>' if over else '<em class="si-ok">Within goal</em>'
        amount = (f"{unit} {used:,.2f} of {unit} {goal:,.2f}" if unit == "INR" else f"{used:,.2f} {unit} of {goal:,.2f} {unit}")
        cards.append(f"""<div class="si-ring"><div class="si-ring-svg">{ring}<b>{share:.0%}</b></div>
<div class="si-ring-txt"><strong>{icon} {escape(label)}</strong><span>{amount}</span><br>{status}</div></div>""")
    html(f'<div class="si-rings">{"".join(cards)}</div>')


def equivalents_cards(rows):
    """Render sourced everyday equivalents as labelled visual cards."""
    cards = "".join(f'<div><i aria-hidden="true">{r["icon"]}</i><b>{r["value"]:,}</b><span>{escape(r["label"])}</span></div>' for r in rows)
    html(f'<div class="si-equiv">{cards}</div>')


def alternatives_cards(ideas):
    """Render numbered lower-impact alternatives as labelled visual cards."""
    cards = "".join(f'<div class="si-alt"><div class="si-num" aria-hidden="true">{i:02d}</div><p>{escape(text)}</p></div>' for i, text in enumerate(ideas, 1))
    html(f'<div class="si-alts">{cards}</div>')


def tip_card(tip):
    """Display one short shopping suggestion in the shared tip-card style."""
    html(f'<div class="si-tip"><small>✨ A SMALL IDEA</small><p>{escape(tip)}</p></div>')


def story_card(text):
    """Display the selected month's summary sentence in a story-card layout."""
    html(f'<div class="si-story"><span aria-hidden="true">📖</span><p><b>Your month in a sentence:</b> {escape(text)}</p></div>')


def empty_state(icon, text):
    """Explain an empty view with a decorative icon and escaped text."""
    html(f'<div class="si-empty"><span aria-hidden="true">{icon}</span>{escape(text)}</div>')


def level_card(level, levels, mood="happy"):
    """Show the eco level as Pip's evolution: the current form large, and all five forms as an evolution path."""
    import mascot
    width = max(level["progress"], 0.02) * 100
    if level["next_name"]:
        nxt = f"{level['to_next']} more eco points until Pip evolves into a {escape(level['next_name'])}"
    else:
        nxt = "Pip is fully evolved — keep growing your forest!"
    current = mascot.growth_stage(mascot.STAGES[min(level["number"], len(mascot.STAGES)) - 1][0])
    big = pet_ui.pet_svg("lv", mood, current, min_scale=1, label=f"Pip at eco level {level['number']}, {level['name']}")
    steps = []
    for index, (threshold, name, _) in enumerate(levels):
        stage = mascot.growth_stage(mascot.STAGES[min(index, len(mascot.STAGES) - 1)][0])
        state = "si-here" if index + 1 == level["number"] else ("si-done" if index + 1 < level["number"] else "si-next")
        mini = pet_ui.pet_svg(f"ev{index}", "happy" if index + 1 <= level["number"] else "calm", stage, min_scale=1,
                              label=f"Pip at level {index + 1}, {name}")
        arrow = '<i class="si-evo-arrow" aria-hidden="true">→</i>' if index < len(levels) - 1 else ""
        steps.append(f'<li class="{state}"><div class="si-evo-pip">{mini}</div><b>{escape(name)}</b><small>{threshold} pts</small></li>{arrow}')
    html(f"""<div class="si-level"><div class="si-big pip-stagebox" title="Tap Pip for a tip">{big}<div class="pip-inline-bubble" role="status" aria-live="polite"></div></div>
<div><p>LEVEL {level['number']} · {level['points']} ECO POINTS</p><h2>Pip is a {escape(level['name'])}</h2><p>{nxt}</p>
<div class="si-bar" role="img" aria-label="{level['progress']:.0%} of the way to Pip's next evolution"><i style="width:{width:.1f}%"></i></div></div></div>
<ol class="si-evo" aria-label="Pip's evolution path">{''.join(steps)}</ol>""")


def points_grid(breakdown):
    """Render the labelled point totals that make up the user's eco score."""
    cells = "".join(f'<div><b class="si-count" style="--to:{value}"></b><small>{escape(label)}</small></div>' for label, value in breakdown.items())
    html(f'<div class="si-points">{cells}</div>')


def medal_grid(items):
    """Render earned and locked milestones with their names and unlocking rules."""
    cards = []
    for item in items:
        state = "si-got" if item["earned"] else "si-locked"
        tag = '<em class="si-ok">Unlocked</em>' if item["earned"] else '<em class="si-over" style="opacity:.8">Locked</em>'
        cards.append(f'<div class="si-medal {state}"><span aria-hidden="true">{item["icon"]}</span><b>{escape(item["name"])}</b>'
                     f'<small>{escape(item.get("rule", ""))}</small>{tag}</div>')
    html(f'<div class="si-grid">{"".join(cards)}</div>')


def wish_card(wish, days, cool_off):
    """Display wishlist status, estimated impact, and elapsed cool-off time."""
    icon = CATEGORY_ICONS.get(wish["product_type"], "🛒")
    if wish["status"] == "waiting":
        badge = '<span class="si-ready">Cool-off complete — decide calmly</span>' if days >= cool_off else f'<span class="si-cool">Cooling off · {cool_off - days} days to go</span>'
    elif wish["status"] == "skipped":
        badge = '<span class="si-ready">⏸️ Skipped</span>'
    else:
        badge = '<span class="si-cool">🛍️ Bought</span>'
    html(f"""<div class="si-wish"><div class="si-wi" aria-hidden="true">{icon}</div>
<div><b>{escape(wish['name'])}</b><p>{escape(wish['product_type'])} · INR {float(wish['price']):,.2f} · {float(wish['estimated_co2']):,.2f} kg CO₂e estimated</p>{badge}</div>
<div class="si-days"><strong>{days}</strong><small>{'day' if days == 1 else 'days'} waited</small></div></div>""")


def brand_panel():
    """Render the sign-in page's studio-style cover with Pip centre stage."""
    import mascot
    pip = pet_ui.pet_svg("pb", "thriving", mascot.growth_stage(30), label="Pip the plant pal cheering")
    html(f"""<section class="si-brand">
<div class="si-wordmark"><span>{wordmark()}</span><small>CONSCIOUS SHOPPING JOURNAL</small></div>
<div class="si-brand-turtle pip-stagebox" aria-hidden="true">{pip}<div class="pip-inline-bubble"></div></div>
<div>
<p class="si-eyebrow">🌱 Small choices · Thoughtful habits</p>
<h2>Small choices.<br><em>A clearer picture.</em></h2>
<p>Your shopping journal for thoughtful spending, everyday habits and a little perspective — with Pip cheering you on.</p>
<div class="si-feats"><span>📊 Monthly dashboard</span><span>☁️ Live CO₂e estimates</span><span>⏸️ Mindful wishlist</span><span>🪴 Pip, your plant pal</span></div>
</div>
</section>""")
