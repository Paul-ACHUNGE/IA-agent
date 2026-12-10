import random
import numpy as np
import gymnasium as gym

# Environnement SANS affichage pendant l'entraînement (beaucoup plus rapide)
env = gym.make("LunarLander-v2")

# Hyper-paramètres
alpha = 0.1            # vitesse d'apprentissage
gamma = 0.99           # importance du futur
epsilon = 1.0          # probabilité d'explorer (100 % au début)
epsilon_decay = 0.995  # epsilon diminue un peu après chaque partie
epsilon_min = 0.01
episodes = 1000
max_steps = 1000

# Découpage de l'état en cases (5 limites = 6 cases par nombre)
state_bins = [np.linspace(-1.0, 1.0, 5) for _ in range(env.observation_space.shape[0])]
n_bins = tuple(len(bins) + 1 for bins in state_bins)
q_table = np.zeros(n_bins + (env.action_space.n,))

def discretize_state(state):
    return tuple(np.digitize(state[i], state_bins[i]) for i in range(len(state)))

# ===== ENTRAÎNEMENT =====
for episode in range(episodes):
    state, _ = env.reset(seed=42)
    state = discretize_state(state)
    total_reward = 0

    for step in range(max_steps):
        # Explorer (hasard) ou exploiter (meilleure action connue) ?
        if random.uniform(0, 1) < epsilon:
            action = env.action_space.sample()
        else:
            action = np.argmax(q_table[state])

        next_state, reward, terminated, truncated, _ = env.step(action)
        next_state = discretize_state(next_state)

        # Mise à jour de la table Q (formule de Bellman)
        old_value = q_table[state][action]
        next_max = np.max(q_table[next_state])
        new_value = (1 - alpha) * old_value + alpha * (reward + gamma * next_max)
        q_table[state][action] = new_value

        state = next_state
        total_reward += reward

        if terminated or truncated:
            break

    if epsilon > epsilon_min:
        epsilon *= epsilon_decay

    if (episode + 1) % 10 == 0:
        print(f"Partie {episode + 1} | Score : {total_reward:.1f} | epsilon : {epsilon:.3f}")

env.close()

# ===== DÉMONSTRATION : on regarde le vaisseau entraîné =====
env = gym.make("LunarLander-v2", render_mode="human")
for _ in range(3):
    state, _ = env.reset(seed=42)
    state = discretize_state(state)
    done = False
    while not done:
        action = np.argmax(q_table[state])   # plus de hasard : seulement ce qu'il a appris
        next_state, reward, terminated, truncated, _ = env.step(action)
        state = discretize_state(next_state)
        done = terminated or truncated
env.close()