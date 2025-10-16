import numpy as np
import random
import math

class Bandit:
    def __init__(self, p):
        self.p = p  # Kans om te winnen met de bandit

    def pull(self):
        # Simuleer spelen met deze bandit
        return 1 if random.random() < self.p else 0

class GittinsIndexPlayer:
    def __init__(self, bandits, trials = 1000, epsilon = 0.1):
        self.bandits = bandits  # lijst van bandits in casino
        self.n = len(bandits)
        self.estimated_probs = np.zeros(self.n)  # Geschatte kans per bandit
        self.attempts = np.zeros(self.n)  # hoeveel keer is er gespeeld met elke bandit wordt hier bijgehouden
        self.gittins_indices = None # TODO: Gittins index initialiseren

        self.trials = trials # aantal keer dat we in het casino zullen spelen
        self.totalRewards = np.zeros(1000) # dit houdt de totale rewards bij
        self.rewardPerBandit = np.full(len(bandits), 0) # houdt de reward bij per bandit
        self.epsilon = epsilon 
    def select_bandit(self):
        # TODO
        if np.random.rand() < self.epsilon:
            selected_arm = np.random.choice(self.bandits)
            return selected_arm
        else:
            selected_arm = np.argmax(self.estimated_rewards)
            return selected_arm


    def update_estimates(self, bandit_index, reward, current_t):
        # Update de statistieken van de bandit. Hier moet je niets aan veranderen.
        self.attempts[bandit_index] += 1
        self.estimated_probs[bandit_index] += (1 / self.attempts[bandit_index]) * (reward - self.estimated_probs[bandit_index])
        self.gittins_indices[bandit_index] = self.calculate_gittins_index(bandit_index, current_t)
        self.totalRewards[current_t] = reward
        self.rewardPerBandit[bandit_index] += reward

    def calculate_gittins_index(self, bandit_index, current_t, gamma=0.9):
        #TODO : implementeer het berekenen van de bandit index per Bandit
        # bandit_index: de gekozen bandit waarvan we de gittins willen berekenen
        # current_t: huidige tijdstap
        # gamma: Discount factor: die mag je als constant beschouwen op 0.9
    
        if self.n == 0:
            return float('inf')
        else:
            exploration_term = math.sqrt((gamma * math.log(current_t)) / (2 * self.n))
            return bandit_index / self.n + exploration_term

    def play(self, trials):
        gamma = 0.9
        total_reward = 0
        num_arms = self.n
        true_rewards = np.random.normal(0, 1, num_arms)
        arm_counts = np.zeros(num_arms)
        estimated_rewards = np.zeros(num_arms)
        average_rewards = []  # Track average reward over time
        total_rewards_arm = np.zeros(num_arms)

        for trial in range(trials):
            pass
            #TODO
            # Kies een bandiet
            gittins_indices = [self.calculate_gittins_index(arm_counts[i], total_rewards_arm[i], trial) for i in range(num_arms)]
            selected_arm = self.select_bandit(gittins_indices)
            # simuleer met deze bandiet te spelen


            reward = np.random.normal(true_rewards[selected_arm], 1)
            total_reward += reward
            # update de kansen
            arm_counts[selected_arm] += 1
            total_rewards_arm[selected_arm] += reward
            estimated_rewards[selected_arm] = total_rewards_arm[selected_arm] / arm_counts[selected_arm]

            # Calculate average reward and store for plotting
            average_reward = total_reward / trial
            average_rewards.append(average_reward)

        return average_rewards, true_rewards, selected_arm

if __name__ == "__main__":
    # Example usage of the Bandit class
    print("Gebruik van de Bandit class:")
    probability_bandit = 0.35
    print("We initialiseren een bandit met kans ", probability_bandit)
    testBandit = Bandit(probability_bandit)
    numberOfWins = 0
    for _ in range(0, 1000):
        numberOfWins += testBandit.pull()
    print("Deze bandiet won op 1000 pogingen: ", numberOfWins)

    print("--------")

    # Example usage of the class: this code below should work with your modifications.
    print("We initialiseren 3 bandits met vaste kansen.")
    bandits = [Bandit(0.2), Bandit(0.5), Bandit(0.75)]
    trials = 1000
    print("We spelen ", str(trials), " keer.")

    # Algorithm, example usage
    player = GittinsIndexPlayer(bandits)
    rewards = player.play(trials)

    # Output results
    total_reward = sum(rewards)
    average_reward = total_reward / trials
    estimated_probs = player.estimated_probs

    print("Finale statistieken: ")
    print("Totale Reward:", total_reward)
    print("Gemiddelde Reward:", average_reward)
    print("Estimated Probabilities:", estimated_probs)
    print("Finale Gittins indices:", player.gittins_indices)
