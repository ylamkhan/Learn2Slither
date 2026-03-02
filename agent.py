import json
import random

class QAgent:
    def __init__(self, learning_rate=0.1, discount_factor=0.9, epsilon=1.0, epsilon_decay=0.995, epsilon_min=0.01):
        self.q_table = {} # Q-table implementation [cite: 143]
        self.lr = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.epsilon_min = epsilon_min
        self.actions = ["UP", "RIGHT", "DOWN", "LEFT"] #[cite: 106]

    def get_q_values(self, state):
        if state not in self.q_table:
            self.q_table[state] = {a: 0.0 for a in self.actions}
        return self.q_table[state]

    def choose_action(self, state, is_learning=True):
        # Exploration vs Exploitation [cite: 146]
        if is_learning and random.uniform(0, 1) < self.epsilon:
            return random.choice(self.actions)
        
        q_values = self.get_q_values(state)
        max_q = max(q_values.values())
        best_actions = [a for a, q in q_values.items() if q == max_q]
        return random.choice(best_actions)

    def learn(self, state, action, reward, next_state):
        # Updating the Q function [cite: 144]
        current_q = self.get_q_values(state)[action]
        next_max_q = max(self.get_q_values(next_state).values())
        
        # Q-Learning Formula
        new_q = current_q + self.lr * (reward + self.gamma * next_max_q - current_q)
        self.q_table[state][action] = new_q

    def decay_epsilon(self):
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

    def save_model(self, filepath): # Export model [cite: 149]
        with open(filepath, 'w') as f:
            json.dump({"q_table": self.q_table, "epsilon": self.epsilon}, f)

    def load_model(self, filepath): # Import model [cite: 150]
        with open(filepath, 'r') as f:
            data = json.load(f)
            self.q_table = data["q_table"]
            self.epsilon = data.get("epsilon", self.epsilon_min)