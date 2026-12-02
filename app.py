import streamlit as st
import pandas as pd
import json
import os
import random

st.set_page_config(
    page_title="ULTIMATE MOG BATTLE 🤫🧏‍♂️",
    page_icon="🗿",
    layout="wide"
)

# Списък с участниците + начален Mog Rating (от 10) и коментар/аура
CONTESTANTS = [
    {
        "id": "clavicular",
        "name": "Clavicular",
        "tag": "Looksmaxxing Boss",
        "base_mog": 9.4,
        "aura_note": "Чист looksmaxxing и jawline фокус — буквално за това е известен.",
        "image": "images/clavicular.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=Clavicular"
    },
    {
        "id": "marlon",
        "name": "Marlon",
        "tag": "CORE / Fashion Week",
        "base_mog": 8.9,
        "aura_note": "Силна визия и стайлинг аура в мемовете и клиповете.",
        "image": "images/marlon.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=Marlon"
    },
    {
        "id": "the_rizzler",
        "name": "The Rizzler",
        "tag": "Rizz Face Legend",
        "base_mog": 8.7,
        "aura_note": "Емблематично изражение и чист meme/rizz фактор без думи.",
        "image": "images/the_rizzler.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=The+Rizzler"
    },
    {
        "id": "ishowspeed",
        "name": "IShowSpeed",
        "tag": "CR7 / Barking Energy",
        "base_mog": 8.2,
        "aura_note": "Огромна енергия и разпознаваемост, макар повече да разчита на хайп, отколкото на quiet mog.",
        "image": "images/ishowspeed.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=IShowSpeed"
    },
    {
        "id": "kai_cenat",
        "name": "Kai Cenat",
        "tag": "AMP / Twitch King",
        "base_mog": 7.9,
        "aura_note": "Топ стриймър и харизма, но в чистия mog формат е по-скоро за шоу и реакции.",
        "image": "images/kai_cenat.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=Kai+Cenat"
    },
    {
        "id": "mrbeast",
        "name": "MrBeast",
        "tag": "YouTube Titan",
        "base_mog": 7.5,
        "aura_note": "Най-голям мащаб в YouTube, но нисък mog рейтинг заради класическата усмивка и фокуса върху предизвикателствата.",
        "image": "images/mrbeast.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=MrBeast"
    },
    {
        "id": "stable_ronaldo",
        "name": "Stable Ronaldo",
        "tag": "FaZe / Fortnite Pro",
        "base_mog": 7.2,
        "aura_note": "Силна стрийм динамика и хумор, средни нива в mog класацията.",
        "image": "images/stable_ronaldo.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=Stable+Ronaldo"
    },
    {
        "id": "nick_eh_30",
        "name": "Nick Eh 30",
        "tag": "Never Back Down",
        "base_mog": 6.8,
        "aura_note": "Позитивен и изчистен имидж, но далеч от класическия edgy mog стил.",
        "image": "images/nick_eh_30.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=Nick+Eh+30"
    },
    {
        "id": "los_pollos",
        "name": "LosPollosTV",
        "tag": "Late Night GOAT",
        "base_mog": 6.5,
        "aura_note": "Култов стриймър за късните часове и спорове, но с нисък базов mog рейтинг.",
        "image": "images/los_pollos.jpg",
        "fallback_url": "https://placehold.co/400x400/1e1e1e/ffffff?text=LosPollosTV"
    }
]

DATA_FILE = "ratings.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {c["id"]: {"scores": [], "wins": 0} for c in CONTESTANTS}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def get_image(person):
    if os.path.exists(person["image"]):
        return person["image"]
    return person["fallback_url"]

def calc_total_mog(person, person_data):
    # Комбинира базовия Mog Rating с гласовете на зрителите
    all_scores = [person["base_mog"]] + person_data["scores"]
    return round(sum(all_scores) / len(all_scores), 2)

data = load_data()

st.title("🤫🧏‍♂️ КОЙ MOGG-ВА НАЙ-МНОГО? (OFFICIAL TIER LIST)")
st.markdown("Всеки има вграден **Base Mog Rating** според интернет мемовете. Дай своята оценка и виж как се променя класацията!")

tab1, tab2, tab3 = st.tabs(["⭐ Оцени всички (1-10)", "⚔️ 1v1 Mog Battle", "🏆 Класация на живо"])

# --- ТАБ 1: ОЦЕНЯВАНЕ НА ВСИЧКИ ---
with tab1:
    st.subheader("Дай своята оценка (Mogg Rating) за всеки:")
    cols = st.columns(3)
    user_ratings = {}

    for idx, person in enumerate(CONTESTANTS):
        pid = person["id"]
        pdata = data.setdefault(pid, {"scores": [], "wins": 0})
        current_mog = calc_total_mog(person, pdata)

        with cols[idx % 3]:
            with st.container(border=True):
                st.image(get_image(person), use_container_width=True)
                st.markdown(f"### {person['name']}")
                st.caption(person["tag"])
                st.write(f"**Base Mog Rating:** `{person['base_mog']} / 10`")
                st.write(f"**Текущ Mog Rating:** **{current_mog} / 10** ({len(pdata['scores'])} гласа от зрители)")
                st.caption(person["aura_note"])

                user_ratings[pid] = st.slider(
                    f"Твоята оценка за {person['name']}",
                    min_value=1,
                    max_value=10,
                    value=int(round(person["base_mog"])),
                    key=f"slider_{pid}"
                )

    st.markdown("---")
    if st.button("🚀 Изпрати всички мои оценки", type="primary", use_container_width=True):
        for pid, score in user_ratings.items():
            data.setdefault(pid, {"scores": [], "wins": 0})["scores"].append(score)
        save_data(data)
        st.success("Оценките ти са добавени към Mog рейтинга!")
        st.rerun()

# --- ТАБ 2: 1v1 BATTLE ---
with tab2:
    st.subheader("⚔️ Кой кого mogg-ва в директен сблъсък?")

    if "pair" not in st.session_state:
        st.session_state.pair = random.sample(CONTESTANTS, 2)

    p1, p2 = st.session_state.pair
    p1_mog = calc_total_mog(p1, data.setdefault(p1["id"], {"scores": [], "wins": 0}))
    p2_mog = calc_total_mog(p2, data.setdefault(p2["id"], {"scores": [], "wins": 0}))

    col1, col_vs, col2 = st.columns([4, 1, 4])

    with col1:
        with st.container(border=True):
            st.image(get_image(p1), use_container_width=True)
            st.markdown(f"<h2 style='text-align: center;'>{p1['name']}</h2>", unsafe_allow_html=True)
            st.markdown(f"<p style='text-align: center;'>Mog Rating: <b>{p1_mog}/10</b></p>", unsafe_allow_html=True)
            if st.button(f"👈 {p1['name']} MOGG-ВА", use_container_width=True, key="win1"):
                data[p1["id"]]["wins"] += 1
                save_data(data)
                st.session_state.pair = random.sample(CONTESTANTS, 2)
                st.rerun()

    with col_vs:
        st.markdown("<h1 style='text-align: center; padding-top: 150px;'>VS</h1>", unsafe_allow_html=True)

    with col2:
        with st.container(border=True):
            st.image(get_image(p2), use_container_width=True)
            st.markdown(f"<h2 style='text-align: center;'>{p2['name']}</h2>", unsafe_allow_html=True)
            st.markdown(f"<p style='text-align: center;'>Mog Rating: <b>{p2_mog}/10</b></p>", unsafe_allow_html=True)
            if st.button(f"{p2['name']} MOGG-ВА 👉", use_container_width=True, key="win2"):
                data[p2["id"]]["wins"] += 1
                save_data(data)
                st.session_state.pair = random.sample(CONTESTANTS, 2)
                st.rerun()

    if st.button("🔄 Смени двойката"):
        st.session_state.pair = random.sample(CONTESTANTS, 2)
        st.rerun()

# --- ТАБ 3: КЛАСАЦИЯ ---
with tab3:
    st.subheader("🏆 Официална Mog класация")

    leaderboard = []
    for person in CONTESTANTS:
        pid = person["id"]
        pdata = data.setdefault(pid, {"scores": [], "wins": 0})
        total_mog = calc_total_mog(person, pdata)

        leaderboard.append({
            "Име": person["name"],
            "Титла": person["tag"],
            "Base Mog": person["base_mog"],
            "Общ Mog Rating": total_mog,
            "Гласове от зрители": len(pdata["scores"]),
            "1v1 Победи": pdata["wins"]
        })

    df = pd.DataFrame(leaderboard)
    df = df.sort_values(by=["Общ Mog Rating", "1v1 Победи"], ascending=False).reset_index(drop=True)
    df.index += 1

    st.dataframe(df, use_container_width=True)
    st.bar_chart(df.set_index("Име")["Общ Mog Rating"])
