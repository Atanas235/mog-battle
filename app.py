import json
import os
import random
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="ULTIMATE MOG BATTLE — LIVE",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .main {
            background: radial-gradient(circle at top, #181c28 0%, #0d1017 65%);
        }
        .hero-box {
            background: linear-gradient(135deg, rgba(255, 215, 64, 0.14), rgba(99, 102, 241, 0.14));
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 18px;
            padding: 24px 28px;
            margin-bottom: 18px;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
        }
        .hero-title {
            font-size: 2.2rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            margin: 0 0 6px 0;
            color: #ffffff;
        }
        .hero-sub {
            font-size: 1.02rem;
            color: #cbd5e1;
            margin: 0;
        }
        .badge-pill {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            background: rgba(250, 204, 21, 0.16);
            color: #facc15;
            border: 1px solid rgba(250, 204, 21, 0.35);
            margin-bottom: 10px;
        }
        .small-gm-tag {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 8px;
            font-size: 0.72rem;
            font-weight: 700;
            background: rgba(148, 163, 184, 0.14);
            color: #e2e8f0;
            border: 1px solid rgba(148, 163, 184, 0.28);
            margin-left: 8px;
            vertical-align: middle;
        }
        .live-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 5px 12px;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 800;
            background: rgba(239, 68, 68, 0.18);
            color: #f87171;
            border: 1px solid rgba(248, 113, 113, 0.45);
            margin-bottom: 10px;
        }
        .mog-card {
            background: rgba(24, 29, 43, 0.88);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 14px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.28);
            transition: transform 0.15s ease, border-color 0.15s ease;
        }
        .mog-card:hover {
            transform: translateY(-2px);
            border-color: rgba(250, 204, 21, 0.5);
        }
        .mog-name {
            font-size: 1.45rem;
            font-weight: 800;
            color: #f8fafc;
            margin: 0 0 4px 0;
        }
        .mog-bio {
            color: #cbd5e1;
            font-size: 0.95rem;
            line-height: 1.45;
            min-height: 64px;
            margin-top: 10px;
            margin-bottom: 12px;
        }
        .vs-box {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100%;
            min-height: 220px;
            font-size: 2.3rem;
            font-weight: 900;
            color: #facc15;
            text-shadow: 0 0 18px rgba(250, 204, 21, 0.35);
        }
        .winner-banner {
            background: linear-gradient(135deg, rgba(34, 197, 94, 0.18), rgba(250, 204, 21, 0.16));
            border: 1px solid rgba(74, 222, 128, 0.45);
            border-radius: 18px;
            padding: 28px;
            text-align: center;
            margin: 18px 0;
        }
        .champ-box {
            background: linear-gradient(135deg, rgba(250, 204, 21, 0.20), rgba(34, 197, 94, 0.16));
            border: 1px solid rgba(250, 204, 21, 0.6);
            border-radius: 18px;
            padding: 28px;
            text-align: center;
            margin: 16px 0;
        }
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 700 !important;
            padding: 0.6rem 1rem !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

CONTESTANTS = [
    {
        "id": "clavicular",
        "name": "Clavicular",
        "tag": "Looksmaxxing Boss",
        "base_mog": 9.4,
        "bio": "Живее за остър jawline, костна структура и пълна концентрация без излишни думи.",
    },
    {
        "id": "marlon",
        "name": "Marlon",
        "tag": "CORE / Fashion Week",
        "base_mog": 8.9,
        "bio": "Появява се с подбран аутфит и хладнокръвна визия, която обръща погледите още преди да каже нещо.",
    },
    {
        "id": "the_rizzler",
        "name": "The Rizzler",
        "tag": "Rizz Face Legend",
        "base_mog":
