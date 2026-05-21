import tkinter as tk
from tkinter import messagebox
from game_solver import Solver
import networkx as nx
import matplotlib.pyplot as plt
import time 

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")
        self.root.configure(bg='#2C3E50')  
        self.solver = Solver()
        self.cells = {}
        
        self.menu_frame = tk.Frame(root, bg='#2C3E50')
        self.menu_frame.pack(pady=5)
        
        self.difficulty_frame = tk.Frame(root, bg='#2C3E50')
        self.difficulty_frame.pack(pady=5)
        
        tk.Label(self.difficulty_frame, text="Difficulty:", bg='#2C3E50', fg='white', font=('Arial', 12)).pack(side=tk.LEFT, padx=5)
        
        button_styles = {
            'font': ('Arial', 10, 'bold'),
            'width': 10,
            'height': 1,
            'border': 0,
            'padx': 10,
            'pady': 5,
        }
        
        tk.Button(self.difficulty_frame, text="Easy", command=lambda: self.new_random_puzzle("easy"),
                 bg='#27AE60', fg='white', **button_styles).pack(side=tk.LEFT, padx=5)
        tk.Button(self.difficulty_frame, text="Medium", command=lambda: self.new_random_puzzle("medium"),
                 bg='#F39C12', fg='white', **button_styles).pack(side=tk.LEFT, padx=5)
        tk.Button(self.difficulty_frame, text="Hard", command=lambda: self.new_random_puzzle("hard"),
                 bg='#C0392B', fg='white', **button_styles).pack(side=tk.LEFT, padx=5)
        
       
     
        tk.Button(self.menu_frame, text="Solve with Arc", command=self.solve_with_arc).pack(side=tk.LEFT, padx=5)
        tk.Button(self.menu_frame, text="Solve with Backtracking", command=self.solve_with_backtracking).pack(side=tk.LEFT, padx=5)
        tk.Button(self.menu_frame, text="Clear", command=self.clear_board).pack(side=tk.LEFT, padx=5)
        tk.Button(self.menu_frame, text="Visualize AC-3", command=self.visualize_ac3).pack(side=tk.LEFT, padx=5)
        
        self.board_frame = tk.Frame(root)
        self.board_frame.pack(padx=10, pady=10)
        
        self.create_board()
        self.draw_grid()
        
    def create_board(self):
        for i in range(9):
            for j in range(9):
                cell = tk.Entry(
                    self.board_frame,
                    width=2,
                    font=('Arial', 18),
                    justify='center'
                )
                cell.grid(row=i, column=j, padx=1, pady=1)
                cell.bind('<KeyRelease>', lambda e, row=i, col=j: self.validate_input(e, row, col))
                self.cells[(i, j)] = cell
                
                if (i in [0, 3, 6] and j in range(9)):
                    cell.grid(pady=(3, 1))
                if (i in range(9) and j in [0, 3, 6]):
                    cell.grid(padx=(3, 1))
    
    def draw_grid(self):
        for i in range(9):
            for j in range(9):
                value = self.solver.board[i][j]
                cell = self.cells[(i, j)]
                cell.delete(0, tk.END)
                if value != 0:
                    cell.insert(0, str(value))
                    cell.config(fg='black')
                else:
                    cell.config(fg='blue')
    
    def validate_input(self, event, row, col):
        cell = self.cells[(row, col)]
        value = cell.get()
        
        if value == '':
            self.solver.board[row][col] = 0
            cell.config(bg='white') 
            return
            
        try:
            num = int(value)
            if 1 <= num <= 9:
                old_value = self.solver.board[row][col]
                self.solver.board[row][col] = 0 
                
                if self.solver.validnumber(row, col, num):
                    self.solver.board[row][col] = num
                    cell.config(bg='white') 
                else:
                    self.solver.board[row][col] = old_value
                    cell.config(bg='#FFB6C1') 
                    messagebox.showwarning("Invalid Move", 
                        f"The number {num} violates Sudoku rules in this position!")
                    cell.delete(0, tk.END)
                    if old_value != 0:
                        cell.insert(0, str(old_value))
            else:
                self.solver.board[row][col] = 0
                cell.delete(0, tk.END)
                cell.config(bg='white')
        except ValueError:
            self.solver.board[row][col] = 0
            cell.delete(0, tk.END)
            cell.config(bg='white')
    
    def print_all_domains(self):
        print("\nCell Domains:")
        for i in range(9):
            for j in range(9):
                if self.solver.board[i][j] == 0: 
                    domain = [n for n in range(1, 10) if self.solver.validnumber(i, j, n)]
                    print(f"Cell ({i},{j}): {domain}")
    
    def new_random_puzzle(self, difficulty="medium"):
        self.solver.randomboard(1, difficulty)
        self.draw_grid()
    
    def solve_with_arc(self):
        start_time = time.time()
        result = self.solver.solve_with_arc_consistency()
        end_time = time.time()
        elapsed_time = end_time - start_time
        
        if result:
            self.draw_grid()
            messagebox.showinfo("Success", f"Puzzle solved with Arc Consistency!\nTime taken: {elapsed_time:.3f} seconds")
        else:
            messagebox.showwarning("Warning", f"Could not solve with Arc Consistency alone.\nTime taken: {elapsed_time:.3f} seconds")
    
    def solve_with_backtracking(self):
        start_time = time.time()
        result = self.solver.solve_backtracking()
        end_time = time.time()
        elapsed_time = end_time - start_time
        
        if result:
            self.draw_grid()
            messagebox.showinfo("Success", f"Puzzle solved with Backtracking!\nTime taken: {elapsed_time:.3f} seconds")
        else:
            messagebox.showerror("Error", f"No solution exists!\nTime taken: {elapsed_time:.3f} seconds")
    
    def clear_board(self):
        self.solver.board.fill(0)
        self.draw_grid()
    
    def visualize_ac3(self):
        G = nx.Graph()
        cell_domains = {}
        for i in range(9):
            for j in range(9):
                cell_key = (i, j)
                value = self.solver.board[i][j]
                if value == 0:
                    domain = [n for n in range(1, 10) if self.solver.validnumber(i, j, n)]
                    cell_domains[cell_key] = domain
                    if not domain:
                        G.add_node(cell_key, label=f"({i},{j})\nΦ", node_color='red')
                    else:
                        color = 'red' if len(domain) > 1 else 'blue'
                        G.add_node(cell_key, label=f"({i},{j})\n{domain}", node_color=color)
                else:
                    cell_domains[cell_key] = [value]
                    G.add_node(cell_key, label=f"({i},{j})\n[{value}]", node_color='blue')

    
        for i in range(9):
            for j in range(9):
                cell1 = (i, j)      
                domain1 = cell_domains[cell1]
                
                for col in range(j + 1, 9):
                    cell2 = (i, col)
                    domain2 = cell_domains[cell2]
                    if any(v in domain2 for v in domain1):
                        G.add_edge(cell1, cell2)
                
                for row in range(i + 1, 9):
                    cell2 = (row, j)
                    domain2 = cell_domains[cell2]
                    if any(v in domain2 for v in domain1):
                        G.add_edge(cell1, cell2)
                
                box_i, box_j = 3 * (i // 3), 3 * (j // 3)
                for bi in range(box_i, box_i + 3):
                    for bj in range(box_j, box_j + 3):
                        if (bi, bj) != cell1 and bi * 9 + bj > i * 9 + j:  
                            cell2 = (bi, bj)
                            domain2 = cell_domains[cell2]
                            if any(v in domain2 for v in domain1):
                                G.add_edge(cell1, cell2)

        pos = {(i, j): (j, -i) for i in range(9) for j in range(9)} 
        plt.figure(figsize=(12, 12))
        node_colors = [G.nodes[node]['node_color'] for node in G.nodes()]
        nx.draw(
            G,
            pos,
            with_labels=False,
            node_size=1000,
            node_color=node_colors,
            font_size=8,
            font_weight="bold",
        )
        labels = nx.get_node_attributes(G, "label")
        nx.draw_networkx_labels(G, pos, labels=labels, font_size=6)
        plt.title("Sudoku AC-3 Constraint Graph")
        plt.show()
    
    def get_mrv_cell(self):
        min_remaining_values = float('inf')
        mrv_cell = None
        
        for i in range(9):
            for j in range(9):
                if self.solver.board[i][j] == 0: 
                    domain = [n for n in range(1, 10) if self.solver.validnumber(i, j, n)]
                    if len(domain) < min_remaining_values:
                        min_remaining_values = len(domain)
                        mrv_cell = (i, j, domain)
        
        return mrv_cell 
    
    def get_lcv_ordered_values(self, row, col, domain):
        # For each value in domain, count how many options it eliminates in neighboring cells
        value_constraints = {}
        
        for value in domain:
            constraints = 0
            # Temporarily place the value
            self.solver.board[row][col] = value
            
            # Check row
            for j in range(9):
                if j != col and self.solver.board[row][j] == 0:
                    constraints += sum(1 for n in range(1, 10) 
                                    if not self.solver.validnumber(row, j, n))
            
            # Check column
            for i in range(9):
                if i != row and self.solver.board[i][col] == 0:
                    constraints += sum(1 for n in range(1, 10) 
                                    if not self.solver.validnumber(i, col, n))
            
            # Check box
            box_row, box_col = 3 * (row // 3), 3 * (col // 3)
            for i in range(box_row, box_row + 3):
                for j in range(box_col, box_col + 3):
                    if (i != row or j != col) and self.solver.board[i][j] == 0:
                        constraints += sum(1 for n in range(1, 10) 
                                        if not self.solver.validnumber(i, j, n))
            
            # Reset the cell
            self.solver.board[row][col] = 0
            value_constraints[value] = constraints
        
        # Sort domain by number of constraints (least constraining first)
        return sorted(domain, key=lambda x: value_constraints[x])
    
    def solve_with_mrv(self):
        mrv_cell = self.get_mrv_cell()
        if not mrv_cell: 
            return True
        
        row, col, domain = mrv_cell
        
        # Get domain values ordered by LCV
        ordered_values = self.get_lcv_ordered_values(row, col, domain)
        
        for num in ordered_values:
            if self.solver.validnumber(row, col, num):
                self.solver.board[row][col] = num
                
                if self.solve_with_mrv():  # Recursive call
                    return True
                
                self.solver.board[row][col] = 0  # Backtrack
                
        return False
    
    def solve_with_mrv_handler(self):
        if self.solve_with_mrv():
            self.draw_grid()
            messagebox.showinfo("Success", "Puzzle solved with MRV!")
        else:
            messagebox.showerror("Error", "No solution exists!")
    
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
    