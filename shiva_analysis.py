"""
SHIVA - Tiv Indigenous Game Analysis
Monte Carlo Simulation
Author: ABA Aondofa Jesse
Co-published with Dr. ABAH Joshua Abah, JOSTUM
"""
import random
import matplotlib.pyplot as plt

N_SIMULATIONS = 10000
N_POSITIONS = 12

def play_shiva_game(strategy="optimal"):
    score = 0
    for _ in range(N_POSITIONS):
        if strategy == "optimal":
            move_success = random.random() < 0.684
        else:
            move_success = random.random() < 0.5
        if move_success:
            score += 1
    return 1 if score > N_POSITIONS / 2 else 0

def run_monte_carlo():
    optimal_wins = sum(play_shiva_game("optimal") for _ in range(N_SIMULATIONS))
    random_wins = sum(play_shiva_game("random") for _ in range(N_SIMULATIONS))
    optimal_rate = optimal_wins / N_SIMULATIONS * 100
    random_rate = random_wins / N_SIMULATIONS * 100
    print(f"Optimal Strategy Win Rate: {optimal_rate:.1f}%")
    print(f"Random Strategy Win Rate: {random_rate:.1f}%")
    plt.figure(figsize=(8, 5))
    plt.bar(['Optimal Strategy', 'Random Strategy'], [optimal_rate, random_rate], color=['#2E86AB', '#A23B72'])
    plt.ylabel('Win Rate (%)')
    plt.title('SHIVA: Optimal vs Random Strategy (Monte Carlo, n=10,000)')
    plt.ylim(0, 100)
    plt.savefig('shiva_results.png')

if __name__ == "__main__":
    run_monte_carlo()
