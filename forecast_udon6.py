import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set font for Thai characters
# Use default font and English labels for better compatibility
plt.rcParams['font.family'] = 'sans-serif'

def run_election_simulation(iterations=10000):
    # 2023 Data (Base Vote Share)
    # Adisak (TST) 34.10%, Juthapat (PT) 28.12%, Anan (MFP) 27.22%
    
    candidates = {
        'Prachachat (Pheu Thai)': {
            'base_share': 0.2812,
            'momentum_range': (1.0, 1.15), # Pheu Thai stable to slightly up
            'incumbent': False,
            'switch_penalty': 0.0
        },
        'Sorasich (People\'s Party)': {
            'base_share': 0.2722,
            'momentum_range': (1.1, 1.3), # Adjusted momentum for People's Party
            'incumbent': False,
            'switch_penalty': 0.0
        },
        'Adisak (Bhumjaithai)': {
            'base_share': 0.3410,
            'momentum_range': (0.8, 1.0), # Party switch penalty + TST brand loss
            'incumbent': True,
            'switch_penalty': 0.15 # 15% loss of base due to party switch
        }
    }

    results = []

    for _ in range(iterations):
        sim_votes = {}
        total_score = 0
        
        for name, data in candidates.items():
            # Randomize momentum
            momentum = np.random.uniform(data['momentum_range'][0], data['momentum_range'][1])
            
            # Calculate score
            score = data['base_share'] * momentum
            
            # Apply switch penalty if applicable
            if data['switch_penalty'] > 0:
                score *= (1 - data['switch_penalty'])
                
            # Incumbent bonus (small local network advantage)
            if data['incumbent']:
                score += np.random.uniform(0.02, 0.05)
            
            sim_votes[name] = score
            total_score += score
            
        # Normalize to 100% (excluding minor candidates for simplicity)
        normalized_votes = {k: (v / total_score) * 100 for k, v in sim_votes.items()}
        results.append(normalized_votes)

    df_results = pd.DataFrame(results)
    return df_results

def plot_results(df):
    plt.figure(figsize=(12, 6))
    
    # Plotting the distribution of predicted vote shares
    for column in df.columns:
        plt.hist(df[column], bins=50, alpha=0.5, label=column)
    
    plt.title('Election Forecast Distribution: Udon Thani District 6 (Monte Carlo Simulation)')
    plt.xlabel('Vote Share (%)')
    plt.ylabel('Frequency')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.savefig('/home/ubuntu/election_forecast_plot.png')
    print("Plot saved to /home/ubuntu/election_forecast_plot.png")

if __name__ == "__main__":
    print("Starting Election Forecast Simulation for Udon Thani District 6...")
    df_sim = run_election_simulation()
    
    # Calculate Summary Statistics
    summary = df_sim.mean().sort_values(ascending=False)
    win_prob = (df_sim.idxmax(axis=1).value_counts() / len(df_sim)) * 100
    
    print("\n--- สรุปผลการพยากรณ์ (ค่าเฉลี่ย) ---")
    print(summary)
    
    print("\n--- โอกาสชนะการเลือกตั้ง (%) ---")
    print(win_prob)
    
    plot_results(df_sim)
    
    # Save summary to file
    with open('/home/ubuntu/forecast_summary.txt', 'w') as f:
        f.write("--- สรุปผลการพยากรณ์ (ค่าเฉลี่ย) ---\n")
        f.write(summary.to_string() + "\n\n")
        f.write("--- โอกาสชนะการเลือกตั้ง (%) ---\n")
        f.write(win_prob.to_string() + "\n")
