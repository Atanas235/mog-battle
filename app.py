import json
import os
import random
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="ULTIMATE MOG BATTLE",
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
        .mog-card {
            background: rgba(24, 29, 43, 0.85);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 16px;
            padding: 18px;
            margin-bottom: 14px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.28);
            transition: transform 0.15s ease, border-color 0.15s ease;
        }
        .mog-card:hover {
            transform: translateY(-2px);
            border-color: rgba(250, 204, 21, 0.5);
        }
        .mog-name {
            font-size: 1.35rem;
            font-weight: 800;
            color: #f8fafc;
            margin: 0 0 4px 0;
        }
        .mog-bio {
            color: #cbd5e1;
            font-size: 0.94rem;
            line-height: 1.45;
            min-height: 62px;
            margin-top: 8px;
            margin-bottom: 12px;
        }
        .vs-box {
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100%;
            min-height: 220px;
            font-size: 2.2rem;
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
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 700 !important;
            padding: 0.55rem 1rem !important;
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


def pick_new_pair() -> list[str]:
    return random.sample([c["id"] for c in CONTESTANTS], 2)


data = load_data()

if "voted_done" not in st.session_state:
    st.session_state.voted_done = False

st.markdown(
    """
    <div class="hero-box">
        <div class="badge-pill">LIVE COMMUNITY ARENA</div>
        <h1 class="hero-title">ULTIMATE MOG BATTLE</h1>
        <p class="hero-sub">
            Оцени участниците от 1 до 10, сблъскай ги в 1v1 дуели и следи класацията в реално време.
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

tab1, tab2, tab3 = st.tabs([
    "⭐ Оцени всички (1–10)",
    "⚔️ 1v1 Дуел",
    "🏆 Класация"
])

with tab1:
    st.markdown("### Дай своята оценка за всеки участник")
    cols = st.columns(3)
    user_ratings = {}

    for idx, person in enumerate(CONTESTANTS):
        pid = person["id"]
        pdata = data.setdefault(pid, {"scores": [], "wins": 0})
        current_mog = calc_total_mog(person, pdata)
        delta_mog = round(current_mog - person["base_mog"], 2)

        with cols[idx % 3]:
            st.markdown(
                f"""
                <div class="mog-card">
                    <span class="badge-pill">{person.get('tag', '')}</span>
                    <div class="mog-name">{person.get('name', '')}</div>
                    <div style="color: #94a3b8; font-size: 0.85rem;">
                        {get_tier_label(current_mog)} • {len(pdata['scores'])} гласа
                    </div>
                    <div class="mog-bio">{person.get('bio', '')}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            m1, m2 = st.columns(2)
            m1.metric("Base Mog", f"{person['base_mog']:.1f}")
            m2.metric("Общ Mog", f"{current_mog:.2f}", f"{delta_mog:+.2f}")

            user_ratings[pid] = st.slider(
                f"Оценка за {person['name']}",
                min_value=1,
                max_value=10,
                value=int(round(person["base_mog"])),
                key=f"slider_{pid}"
            )
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    if st.button("🚀 Изпрати оценките", type="primary", use_container_width=True):
        for pid, score in user_ratings.items():
            data.setdefault(pid, {"scores": [], "wins": 0})["scores"].append(score)
        save_data(data)
        st.session_state.voted_done = True
        st.rerun()

with tab2:
    st.markdown("### Директен 1v1 сблъсък")

    # Гарантираме, че в session_state има валидни ID-та, дори при стар кеш
    pair_ids = st.session_state.get("pair_ids")
    if (
        not isinstance(pair_ids, list)
        or len(pair_ids) != 2
        or pair_ids[0] not in CONTESTANTS_BY_ID
        or pair_ids[1] not in CONTESTANTS_BY_ID
    ):
        st.session_state.pair_ids = pick_new_pair()

    p1 = CONTESTANTS_BY_ID[st.session_state.pair_ids[0]]
    p2 = CONTESTANTS_BY_ID[st.session_state.pair_ids[1]]

    p1_data = data.setdefault(p1["id"], {"scores": [], "wins": 0})
    p2_data = data.setdefault(p2["id"], {"scores": [], "wins": 0})
    p1_mog = calc_total_mog(p1, p1_data)
    p2_mog = calc_total_mog(p2, p2_data)

    col1, col_vs, col2 = st.columns([5, 1, 5])

    with col1:
        st.markdown(
            f"""
            <div class="mog-card">
                <span class="badge-pill">{p1.get('tag', '')}</span>
                <div class="mog-name">{p1.get('name', '')}</div>
                <div style="color: #facc15; font-weight: 700; margin-top: 4px;">
                    Mog Rating: {p1_mog:.2f} / 10 • Победи: {p1_data['wins']}
                </div>
                <div class="mog-bio">{p1.get('bio', '')}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button(f"{p1['name']} mogg-ва", type="primary", use_container_width=True, key="win1"):
            data[p1["id"]]["wins"] += 1
            save_data(data)
            st.session_state.pair_ids = pick_new_pair()
            st.rerun()

    with col_vs:
        st.markdown('<div class="vs-box">VS</div>', unsafe_allow_html=True)

    with col2:
        st.markdown(
            f"""
            <div class="mog-card">
                <span class="badge-pill">{p2.get('tag', '')}</span>
                <div class="mog-name">{p2.get('name', '')}</div>
                <div style="color: #facc15; font-weight: 700; margin-top: 4px;">
                    Mog Rating: {p2_mog:.2f} / 10 • Победи: {p2_data['wins']}
                </div>
                <div class="mog-bio">{p2.get('bio', '')}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button(f"{p2['name']} mogg-ва", type="primary", use_container_width=True, key="win2"):
            data[p2["id"]]["wins"] += 1
            save_data(data)
            st.session_state.pair_ids = pick_new_pair()
            st.rerun()

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    if st.button("🔄 Нова двойка", use_container_width=True):
        st.session_state.pair_ids = pick_new_pair()
        st.rerun()

with tab3:
    st.markdown("### Класация на живо")

    leaderboard = []
    for person in CONTESTANTS:
        pid = person["id"]
        pdata = data.setdefault(pid, {"scores": [], "wins": 0})
        total_mog = calc_total_mog(person, pdata)

        leaderboard.append({
            "Участник": person.get("name", ""),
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
