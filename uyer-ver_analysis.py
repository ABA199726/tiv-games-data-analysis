"""
UYER-VER - Tiv Indigenous Game Analysis
Monte Carlo Simulation
Author: ABA Aondofa Jesse
Co-published with Dr. ABAH Joshua Abah, JOSTUM
"""
import random
import matplotlib.pyplot as plt

N_SIMULATIONS = 10000
N_ROUNDS = 10

def play_uyer_ver(strategy="optimal"):
    score = 0
    for _ in range(N_ROUNDS):
        if strategy == "optimal":
            success = random.random() < 0.712
        else:
            success = random.random() < 0.5
        if success:
            score += 1
    return 1 if score > N_ROUNDS / 2 else 0

def run_monte_carlo():
    optimal_wins = sum(play_uyer_ver("optimal") for _ in range(N_SIMULATIONS))
    random_wins = sum(play_uyer_ver("random") for _ in range(N_SIMULATIONS))
    optimal_rate = optimal_wins / N_SIMULATIONS * 100
    random_rate = random_wins / N_SIMULATIONS * 100
    print(f"Optimal Strategy Win Rate: {optimal_rate:.1f}%")
    print(f"Random Strategy Win Rate: {random_rate:.1f}%")
    plt.figure(figsize=(8, 5))
    plt.bar(['Optimal Strategy', 'Random Strategy'], [optimal_rate, random_rate], color=['#1B9E77', '#D95F02'])
    plt.ylabel('Win Rate (%)')
    plt.title('UYER-VER: Optimal vs Random Strategy (Monte Carlo, n=10,000)')
    plt.ylim(0, 100)
    plt.savefig('uyer_ver_results.png')

if __name__ == "__main__":
    run_monte_carlo()
