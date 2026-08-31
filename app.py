import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Treasure Box — Reinforcement Learning",
    page_icon="🎮",
    layout="wide"
)

# -----------------------------
# Session state
# -----------------------------
if "round" not in st.session_state:
    st.session_state.round = 1
    st.session_state.score = 0
    st.session_state.selected = None
    st.session_state.history = []
    st.session_state.counts = {"A": [0, 0], "B": [0, 0], "C": [0, 0]}

def reset_game():
    st.session_state.round = 1
    st.session_state.score = 0
    st.session_state.selected = None
    st.session_state.history = []
    st.session_state.counts = {"A": [0, 0], "B": [0, 0], "C": [0, 0]}

def environment(round_no):
    # The environment changes after Round 5.
    if round_no <= 5:
        return {"A": -10, "B": 10, "C": 2}
    return {"A": 10, "B": -10, "C": 2}

def best_action():
    averages = {}
    for action, (n, total) in st.session_state.counts.items():
        averages[action] = total / n if n else None
    tried = {a: v for a, v in averages.items() if v is not None}
    if not tried:
        return "—"
    return max(tried, key=tried.get)

def choose(action):
    if st.session_state.selected is not None:
        return

    rewards = environment(st.session_state.round)
    reward = rewards[action]

    st.session_state.selected = action
    st.session_state.score += reward

    n, total = st.session_state.counts[action]
    st.session_state.counts[action] = [n + 1, total + reward]

    st.session_state.history.append({
        "Round": st.session_state.round,
        "Action": f"Box {action}",
        "Reward": reward,
        "Total Score": st.session_state.score
    })

def next_round():
    if st.session_state.selected is None:
        st.warning("Choose a box first!")
        return

    if st.session_state.round >= 10:
        return

    st.session_state.round += 1
    st.session_state.selected = None

# -----------------------------
# Styling
# -----------------------------
st.markdown("""
<style>
.main-title {
    font-size: 3rem;
    font-weight: 800;
    margin-bottom: 0;
}
.subtitle {
    font-size: 1.2rem;
    color: #b9c7e6;
    margin-bottom: 1.5rem;
}
.box-title {
    text-align:center;
    font-size:1.6rem;
    font-weight:700;
}
.reward {
    text-align:center;
    font-size:2.5rem;
    font-weight:800;
    padding:10px;
}
.info-card {
    padding: 1rem;
    border-radius: 14px;
    background: rgba(255,255,255,0.06);
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎮 Treasure Box</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">A simple Reinforcement Learning game — learn by trial and error!</div>',
    unsafe_allow_html=True
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("👩‍🏫 Teacher Panel")
    st.write("Use this screen while students vote A, B, or C in your online class.")

    if st.button("🔄 New Game", use_container_width=True):
        reset_game()
        st.rerun()

    st.divider()
    st.subheader("🎯 Reward Rules")
    st.write("🪙 Good choice: **+10**")
    st.write("🙂 Small reward: **+2**")
    st.write("💣 Trap: **−10**")

    st.divider()
    st.subheader("🧠 Teaching Questions")
    st.write("• Which box looks best?")
    st.write("• Should we always choose the best-known box?")
    st.write("• When should we explore?")
    st.write("• What happens when the environment changes?")

# -----------------------------
# Scoreboard
# -----------------------------
c1, c2, c3, c4 = st.columns(4)
c1.metric("Round", f"{st.session_state.round} / 10")
c2.metric("Score", st.session_state.score)
c3.metric("Best Learned Action", f"Box {best_action()}")
c4.metric("Mode", "Learning")

# -----------------------------
# Environment change message
# -----------------------------
if st.session_state.round == 6:
    st.warning(
        "⚠️ **The environment has changed!** "
        "The reward pattern is now different. Don't blindly follow your old strategy."
    )

if st.session_state.selected is None:
    st.info(
        "🎯 Ask your students to vote in the chat: **A, B, or C**. "
        "Then click the chosen box below."
    )
else:
    action = st.session_state.selected
    reward = environment(st.session_state.round)[action]

    if reward > 0:
        st.success(
            f"🎉 **Box {action} gave a reward of +{reward}!** "
            "The agent learned something from this trial."
        )
    else:
        st.error(
            f"💥 **Box {action} gave a reward of {reward}!** "
            "The agent should reconsider its strategy."
        )

# -----------------------------
# Boxes
# -----------------------------
st.subheader("📦 Choose a Treasure Box")

cols = st.columns(3)
labels = {
    "A": ("🟦", "BOX A"),
    "B": ("🟩", "BOX B"),
    "C": ("🟥", "BOX C"),
}

for col, action in zip(cols, ["A", "B", "C"]):
    with col:
        emoji, title = labels[action]
        st.markdown(
            f'<div class="box-title">{emoji}<br>{title}</div>',
            unsafe_allow_html=True
        )

        disabled = st.session_state.selected is not None
        if st.button(
            f"Choose {action}",
            key=f"choose_{action}",
            disabled=disabled,
            use_container_width=True
        ):
            choose(action)
            st.rerun()

# -----------------------------
# Controls
# -----------------------------
st.write("")
control1, control2 = st.columns(2)

with control1:
    if st.button(
        "➡️ Next Round",
        use_container_width=True,
        disabled=st.session_state.selected is None
    ):
        next_round()
        st.rerun()

with control2:
    if st.button("🧠 Show Learning", use_container_width=True):
        st.session_state.show_learning = True

# -----------------------------
# Learning explanation
# -----------------------------
st.divider()
st.subheader("🧠 RL Connection")

st.markdown("""
| Game Element | Reinforcement Learning |
|---|---|
| 👩‍🎓 Student | **Agent** |
| 📦 Choose A/B/C | **Action** |
| 🎮 Game | **Environment** |
| 🪙 +10 / 🙂 +2 / 💣 −10 | **Reward** |
| 🔄 Repeated rounds | **Learning through experience** |
| 🔎 Trying another box | **Exploration** |
| 🎯 Choosing a known good box | **Exploitation** |
| 🧠 Strategy developed over time | **Policy** |
""")

# -----------------------------
# Learning data
# -----------------------------
st.subheader("📊 Learning History")

if st.session_state.history:
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True, hide_index=True)

    averages = []
    for action in ["A", "B", "C"]:
        n, total = st.session_state.counts[action]
        averages.append({
            "Box": action,
            "Times Tried": n,
            "Total Reward": total,
            "Average Reward": round(total / n, 2) if n else "Not tried"
        })

    st.subheader("📈 Experience So Far")
    st.dataframe(
        pd.DataFrame(averages),
        use_container_width=True,
        hide_index=True
    )
else:
    st.caption("No experience yet. Choose a box to begin learning.")

# -----------------------------
# End-of-game discussion
# -----------------------------
if st.session_state.round == 10 and st.session_state.selected is not None:
    st.divider()
    st.success(
        f"🏆 **Episode complete! Final score: {st.session_state.score}**"
    )
    st.subheader("🎓 Ask the class")
    st.markdown("""
    1. Did anyone tell the agent which box was correct?
    2. How did the agent improve?
    3. What happened when the environment changed?
    4. Should an agent always exploit its best-known action?
    5. Why is exploration sometimes necessary?

    **Key idea:** Reinforcement Learning is learning which actions are useful
    by interacting with an environment and receiving rewards or penalties.
    """)
