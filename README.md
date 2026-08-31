# 🎮 Treasure Box — Reinforcement Learning Classroom Game

A simple Streamlit game for teaching Reinforcement Learning through trial and error.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository.
2. Upload `app.py` and `requirements.txt`.
3. Open Streamlit Community Cloud.
4. Create a new app.
5. Select your GitHub repository.
6. Select `app.py` as the main file.
7. Deploy.

Your app will receive a public `streamlit.app` URL that you can share with students.

## Classroom flow

- Students vote A/B/C in the online class chat.
- Teacher clicks the selected box.
- The game reveals the reward.
- Repeat for 10 rounds.
- After Round 5 the environment changes.
- Discuss exploration, exploitation, reward, agent, action, environment and learning.
