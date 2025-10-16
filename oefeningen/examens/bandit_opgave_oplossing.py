import numpy as np
import random

class Bandit:
    def __init__(self, p):
        self.p = p  # Probability of winning with this bandit

    def pull(self):
        # Simulate pulling the lever of this bandit
        return 1 if random.random() < self.p else 0

class EpsilonGreedyPlayer:
    def __init__(self, bandits, epsilon=0.1):
        self.bandits = bandits  # List of bandits in the casino
        
        self.n = len(bandits)
        self.estimated_probs = np.zeros(self.n)  # Estimated probability of each bandit
        self.attempts = np.zeros(self.n)  # Number of times each bandit has been played
        self.epsilon = epsilon  # Probability of exploration

    def select_bandit(self):
        # Epsilon-greedy strategy for selecting a bandit
        if random.random() < self.epsilon:
            # Explore: select a random bandit
            return random.randint(0, self.n - 1)
        else:
            # Exploit: select the bandit with the highest estimated probability
            return np.argmax(self.estimated_probs)

    def update_estimates(self, bandit_index, reward):
        # Update the estimated probabilities based on the reward received
        self.attempts[bandit_index] += 1
        self.estimated_probs[bandit_index] += (1 / self.attempts[bandit_index]) * (reward - self.estimated_probs[bandit_index])

    def play(self, trials):
        rewards = []
        for _ in range(trials):
            # Select a bandit using the epsilon-greedy strategy
            bandit_index = self.select_bandit()
            # Simulate pulling the selected bandit's lever
            reward = self.bandits[bandit_index].pull()
            # Update the estimated probabilities
            self.update_estimates(bandit_index, reward)
            # Store the reward
            rewards.append(reward)
        return rewards

if __name__ == "__main__":
    # Example usage of the Bandit class
    print("We demonstrate the use of the Bandit class.")
    probability_bandit = 0.35
    print("We initialize a bandit with probability", probability_bandit)
    testBandit = Bandit(probability_bandit)
    numberOfWins = 0
    for _ in range(1000):
        numberOfWins += testBandit.pull()
    print("This bandit won this many times out of 1000 attempts:", numberOfWins)
    print("--------")

    # Example usage of the EpsilonGreedyPlayer class
    print("We initialize 3 bandits with fixed probabilities.")
    bandits = [Bandit(0.2), Bandit(0.5), Bandit(0.75)]
    trials = 1000
    print("We let our player play", str(trials), "times.")

    # Use epsilon-greedy strategy
    player = EpsilonGreedyPlayer(bandits, epsilon=0.1)
    rewards = player.play(trials)

    # Output results
    total_reward = sum(rewards)
    average_reward = total_reward / trials
    estimated_probs = player.estimated_probs

    print("Final statistics:")
    print("Total Reward:", total_reward)
    print("Average Reward:", average_reward)
    print("Estimated probabilities:", estimated_probs)
