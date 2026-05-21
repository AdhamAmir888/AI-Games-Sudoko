import time
from game_solver import Solver
import matplotlib.pyplot as plt

def run_analysis(num_trials=5):
    difficulties = ['easy', 'medium', 'hard']
    results = {diff: {'arc': [], 'backtrack': []} for diff in difficulties}
    
    for difficulty in difficulties:
        print(f"\nAnalyzing {difficulty} puzzles...")
        for trial in range(num_trials):
            solver = Solver()
            solver.randomboard(1, difficulty)  
            
            initial_board = solver.board.copy()
            
            print(f"Trial {trial + 1}: Running Arc Consistency...")
            solver.board = initial_board.copy()
            start_time = time.time()
            arc_success = solver.solve_with_arc_consistency()
            arc_time = time.time() - start_time
            
            print(f"Trial {trial + 1}: Running Backtracking...")
            solver.board = initial_board.copy()
            start_time = time.time()
            backtrack_success = solver.solve_backtracking()
            backtrack_time = time.time() - start_time
            
            results[difficulty]['arc'].append(arc_time)
            results[difficulty]['backtrack'].append(backtrack_time)
    
    return results

def plot_results(results):
    difficulties = list(results.keys())
    
    arc_times = [sum(results[d]['arc'])/len(results[d]['arc']) for d in difficulties]
    backtrack_times = [sum(results[d]['backtrack'])/len(results[d]['backtrack']) for d in difficulties]
    
    x = range(len(difficulties))
    width = 0.35
    
    plt.figure(figsize=(10, 6))
    plt.bar([i - width/2 for i in x], arc_times, width, label='Arc Consistency', color='blue')
    plt.bar([i + width/2 for i in x], backtrack_times, width, label='Backtracking', color='red')
    
    plt.ylabel('Average Time (seconds)')
    plt.title('Solving Time by Difficulty and Method')
    plt.xticks(x, difficulties)
    plt.legend()
    
    plt.savefig('performance_comparison.png')
    plt.show()
    plt.close()

if __name__ == "__main__":
    results = run_analysis()
    plot_results(results)
    
    for difficulty in results:
        print(f"\n=== {difficulty.upper()} PUZZLES ===")
        print(f"Arc Consistency average time: {sum(results[difficulty]['arc'])/len(results[difficulty]['arc']):.3f} seconds")
        print(f"Backtracking average time: {sum(results[difficulty]['backtrack'])/len(results[difficulty]['backtrack']):.3f} seconds") 