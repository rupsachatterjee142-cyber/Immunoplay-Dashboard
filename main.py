import pandas as pd
import time

def calculate_immune_score(habits):
    # Biological logic for the game
    score = (habits['sleep'] * 10) - (habits['stress'] * 5) + (habits['exercise'] * 2)
    return max(0, min(100, score))

print("--- 🛡️ IMMUNOPLAY: BIO-RESILIENCE SIMULATOR ---")
print("Analyzing T-Cell and Cortisol response parameters...\n")
time.sleep(1)

# User Inputs
sleep = float(input("Enter hours of sleep: "))
stress = float(input("Enter stress level (1-10): "))
exercise = float(input("Enter exercise minutes: "))

habits = {'sleep': sleep, 'stress': stress, 'exercise': exercise}
final_score = calculate_immune_score(habits)

print(f"\nResults: Your Immune Resilience Score is {final_score}/100")

if final_score > 70:
    print("Status: Strong Cytokine Support. High resistance to pathogens.")
else:
    print("Status: Elevated Cortisol. Immune system suppression detected.")