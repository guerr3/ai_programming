import numpy as np
import random

class Bandit:
    def __init__(self, p):
        self.p = p  # Kans om te winnen met de bandiet

    def pull(self):
        # Simuleer het spelen op deze bandiet
        return 1 if random.random() < self.p else 0

class smartStrategyPlayer:
    #TODO geef deze methode een betere naam, die overeenkomt met je gekozen algoritme
    def __init__(self, bandits,epsilon=0.1):
        self.bandits = bandits # lijst van een aantal bandieten in een casino
        # eventuele extra parameters kan je hier toevoegen
        self.n = len(bandits)
        self.estimated_probs = np.zeros(self.n)  # geschatte kans van elke bandiet in een lijstje
        self.attempts = np.zeros(self.n)  # aantal keer dat elke bandiet werd gespeeld
        self.epsilon = epsilon

    def select_bandit(self):
        # Implement the epsilon-greedy strategy
        if random.random() < self.epsilon:
            # Explore: choose a random bandit
            return random.randint(0, self.n - 1)
        else:
            # Exploit: choose the bandit with the highest estimated probability
            return np.argmax(self.estimated_probs)

    def update_estimates(self, bandit_index, reward):
        # Update de statistieken van de bandiet
        # deze code is gegeven, hier moet je niets aan veranderen
        self.attempts[bandit_index] += 1
        self.estimated_probs[bandit_index] += (1 / self.attempts[bandit_index]) * (reward - self.estimated_probs[bandit_index])

    def play(self, trials):
        rewards = []
        for _ in range(trials):
            #TODO
            # Kies een bandiet
            selected = self.select_bandit()
            # simuleer met deze bandiet te spelen
            reward = self.bandits[selected].pull()
            # update de kansen
            self.update_estimates(selected,reward)
            
            # hou de rewards bij in een lijstje
            rewards.append(reward)
        return rewards


if __name__ == "__main__":
    # Voorbeeld gebruik van de bandit
    print("We demonstereren het gebruik van de Bandit klasse.")
    probability_bandit = 0.35
    print("We initialiseren een bandit met kans ", probability_bandit)
    testBandit = Bandit(probability_bandit)
    numberOfWins = 0
    for _ in range(0,1000):
        numberOfWins += testBandit.pull()
    print("Deze bandit heeft op 1000 pogingen dit aantal keer laten winnen: ", numberOfWins)
    print("--------")

    # Voorbeeld gebruik van de klasse: deze code hieronder moet werken met je aanpassingen.
    print("We initialiseren 3 bandits met vaste kansen.")
    bandits = [Bandit(0.2), Bandit(0.5), Bandit(0.75)]
    trials = 1000
    print("We laten onze speler ", str(trials), " keer spelen.")

    # algoritme, voorbeeldgebruik
    player = smartStrategyPlayer(bandits)
    rewards = player.play(trials)

    # Output resultaten
    total_reward = sum(rewards)
    average_reward = total_reward / trials
    estimated_probs = player.estimated_probs

    print("Dit zijn de eindstatistieken: ")
    print("Totale Reward:", total_reward)
    print("Gemiddelde Reward:", average_reward)
    print("Geschatte kansen:", estimated_probs)
