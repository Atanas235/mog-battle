import json
import os
import random
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="ULTIMATE MOG BATTLE — LIVE",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="collapsed"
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
    unsafe_allow_html=True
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
        "base_mog": 8.7,
        "bio": "Едно повдигане на веждата и поглед в камерата са му достатъчни да превземе целия таймлайн.",
    },
    {
        "id": "ishowspeed",
        "name": "IShowSpeed",
        "tag": "CR7 / Full Chaos",
        "base_mog": 8.2,
        "bio": "Влиза в кадър със спринт, вик за Роналдо и толкова сурова енергия, че заглушава всичко наоколо.",
    },
    {
        "id": "kai_cenat",
        "name": "Kai Cenat",
        "tag": "AMP / Marathon King",
        "base_mog": 7.9,
        "bio": "Прави маратони и събира целия интернет в стаята си — повече харизма и шоу, отколкото тихо mogg-ване.",
    },
    {
        "id": "mrbeast",
        "name": "MrBeast",
        "tag": "YouTube Titan",
        "base_mog": 7.5,
        "bio": "Раздава милиони и прави гигантски продукции, но усмивката му е по-скоро за thumbnail, отколкото за mog битка.",
    },
    {
        "id": "stable_ronaldo",
        "name": "Stable Ronaldo",
        "tag": "FaZe / Stream Menace",
        "base_mog": 7.2,
        "bio": "Спор за глупости в дискорд, рязък хумор и пълна непредсказуемост в разгара на всеки стрийм.",
    },
    {
        "id": "nick_eh_30",
        "name": "Nick Eh 30",
        "tag": "GTA 6 Marathon / NPC Terror",
        "base_mog": 6.8,
        "bio": "В GTA 6 маратона му дори NPC-тата по улиците се плашат от него и тръгват да бягат, щом го видят да идва.",
    },
    {
        "id": "los_pollos",
        "name": "LosPollosTV",
        "tag": "Late Night GOAT",
        "base_mog": 6.5,
        "bio": "Нощен стриймър с тежки мнения, спорове до сутринта и вечно недоволство от някого в чата.",
    },
]

CONTESTANTS_BY_ID = {c["id"]: c for c in CONTESTANTS}
DATA_FILE = "ratings.json"


def load_data() -> dict:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {c["id"]: {"scores": [], "wins": 0} for c in CONTESTANTS}


def save_data(data: dict) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def calc_total_mog(person: dict, person_data: dict) -> float:
    scores = person_data.get("scores", [])
    all_scores = [person["base_mog"]] + scores
    return round(sum(all_scores) / len(all_scores), 2)


def get_tier_label(rating: float) -> str:
    if rating >= 9.0:
        return "S+ GODLIKE MOG"
    if rating >= 8.2:
        return "A TIER AURA"
    if rating >= 7.3:
        return "B TIER SOLID"
    return "C TIER UNDERDOG"


def init_live_bracket() -> None:
    all_ids = [c["id"] for c in CONTESTANTS]
    random.shuffle(all_ids)
    st.session_state.alive_ids = all_ids
    st.session_state.eliminated_ids = []
    st.session_state.round_num = 1
    st.session_state.last_ko = None
    st.session_state.live_pair = all_ids[:2] if len(all_ids) >= 2 else []


def ensure_live_pair() -> None:
    alive = [
        pid for pid in st.session_state.get("alive_ids", [])
        if pid in CONTESTANTS_BY_ID and pid not in st.session_state.get("eliminated_ids", [])
    ]
    st.session_state.alive_ids = alive

    pair = st.session_state.get("live_pair", [])
    valid_pair = [pid for pid in pair if pid in alive]
    if len(valid_pair) < 2 and len(alive) >= 2:
        valid_pair = random.sample(alive, 2)
    st.session_state.live_pair = valid_pair


data = load_data()

if "voted_done" not in st.session_state:
    st.session_state.voted_done = False
if "alive_ids" not in st.session_state:
    init_live_bracket()

ensure_live_pair()

st.markdown(
    """
    <div class="hero-box">
        <div class="badge-pill">LIVE COMMUNITY ARENA</div>
        <h1 class="hero-title">ULTIMATE MOG BATTLE</h1>
        <p class="hero-sub">
            Първо виж класацията, след това влез в Live 1v1 битката с елиминация или дай оценките си.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if st.session_state.voted_done:
    st.markdown(
        """
        <div class="winner-banner">
            <h2 style="margin: 0 0 8px 0; color: #4ade80;">
                Благодаря, че гласува, ти сега си най-големият mogger
            </h2>
            <p style="margin: 0; color: #e2e8f0;">
                Оценките ти вече са записани и обновиха общата класация.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Върни се в класацията", type="primary", use_container_width=True):
        st.session_state.voted_done = False
        st.rerun()
    st.stop()

# Първо Класацията, след това LIVE 1v1 Битката, накрая Оценяването
tab_ranking, tab_battle, tab_rate = st.tabs([
    "🏆 Класация",
    "⚔️ LIVE 1v1 Битка",
    "⭐ Оцени всички (1–10)"
])

with tab_ranking:
    st.markdown("### Класация на живо")

    leaderboard = []
    for person in CONTESTANTS:
        pid = person["id"]
        pdata = data.setdefault(pid, {"scores": [], "wins": 0})
        total_mog = calc_total_mog(person, pdata)
        status = "Елиминиран" if pid in st.session_state.eliminated_ids else "В играта"

        leaderboard.append({
            "Участник": person.get("name", ""),
            "Статус (Live)": status,
            "Тиър": get_tier_label(total_mog),
            "Base Mog": person["base_mog"],
            "Общ Mog Rating": total_mog,
            "Гласове": len(pdata["scores"]),
            "1v1 Победи": pdata["wins"],
            "Био": person.get("bio", ""),
        })

    df = pd.DataFrame(leaderboard)
    df = df.sort_values(
        by=["Общ Mog Rating", "1v1 Победи"],
        ascending=False
    ).reset_index(drop=True)
    df.index += 1

    top1 = df.iloc[0]
    st.markdown(
        f"""
        <div class="mog-card" style="border-color: rgba(250, 204, 21, 0.55);">
            <span class="badge-pill">#1 ЛИДЕР В КЛАСАЦИЯТА</span>
            <div class="mog-name">{top1['Участник']} — {top1['Общ Mog Rating']:.2f} / 10</div>
            <div style="color: #cbd5e1; margin-top: 6px;">{top1['Био']}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.dataframe(df, use_container_width=True)
    st.bar_chart(df.set_index("Участник")["Общ Mog Rating"])

with tab_battle:
    alive_ids = st.session_state.alive_ids
    eliminated_ids = st
