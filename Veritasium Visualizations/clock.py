import numpy as np
import matplotlib.pyplot as plt

clock = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
last_position = []
num_simulations = 10000

prob_history = []

for i in range(num_simulations):
    colored = []          
    current_index = 11   

    while len(np.unique(colored)) < 12:  
        r = np.random.rand()
        if r < 0.5:
            current_index = (current_index - 1) % 12
        else:
            current_index = (current_index + 1) % 12

        current_position = clock[current_index]
        colored.append(current_position)

        if len(np.unique(colored)) == 12:
            last_colored = current_position

    last_position.append(last_colored)

    prob_history.append(last_position.count(6)/len(last_position))

print(f"Estimated probability that last colored = 6: {prob_history[-1]:.4f}")


plt.figure(figsize=(10,5))
plt.plot(prob_history)
plt.xlabel("Number of simulations")
plt.ylabel("Probability(last colored = 6)")
plt.title("Monte Carlo estimate using your logic")
plt.grid(True)
plt.show()
