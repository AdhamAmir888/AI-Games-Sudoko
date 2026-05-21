import numpy as np
import random
from collections import deque
import time

class Solver:
    def __init__(self):

         #Use to check backtrack w en arc m4 7y3rf y7lha
        #self.board = np.zeros((9, 9), dtype=int)

        #Use to check Arc
    #     self.board = np.array([
    #     [5, 3, 4, 6, 7, 8, 9, 1, 2],
    #     [6, 7, 2, 1, 9, 5, 3, 4, 8],
    #     [1, 9, 8, 3, 4, 2, 5, 6, 7],
    #     [8, 5, 9, 7, 6, 1, 4, 2, 3],
    #     [4, 2, 6, 8, 5, 3, 7, 9, 1],
    #     [7, 1, 3, 9, 2, 4, 8, 5, 6],
    #     [9, 6, 1, 5, 3, 7, 2, 8, 4],
    #     [2, 8, 7, 4, 1, 9, 6, 3, 5],
    #     [3, 4, 5, 2, 8, 6, 1, 7, 9]
    # ])
        self.board = np.array([
     [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
])
        self.domains = {} 
        self.neighbors = {}  

    def initialize_domains_and_neighbors(self):
        for r in range(9):
            for c in range(9):
                if self.board[r, c] == 0:
                    self.domains[(r, c)] = set(range(1, 10))  
                else:
                    self.domains[(r, c)] = {self.board[r, c]} 

               
                neighbors = set()
                for i in range(9):
                    if i != c:
                        neighbors.add((r, i))  
                    if i != r:
                        neighbors.add((i, c))  

                subgrid_row, subgrid_col = (r // 3) * 3, (c // 3) * 3
                for i in range(subgrid_row, subgrid_row + 3):
                    for j in range(subgrid_col, subgrid_col + 3):
                        if (i, j) != (r, c):
                            neighbors.add((i, j))  

                self.neighbors[(r, c)] = neighbors

    def arc_consistency(self):
        arcs = deque()
        for cell in self.domains:
            for neighbor in self.neighbors[cell]:
                arcs.append((cell, neighbor))
        while arcs:
            cell, neighbor = arcs.popleft()
            if self.revise(cell, neighbor):
                if not self.domains[cell]:
                    return False  
                
                for other_neighbor in self.neighbors[cell] - {neighbor}:
                    arcs.append((other_neighbor, cell))
        return True

    def revise(self, cell, neighbor):#bt2ll domain elcell 
        revised = False
        for value in set(self.domains[cell]):
            consistent = False
            for other_value in self.domains[neighbor]:
                if value != other_value:
                    consistent = True # value 7ytsab m4 7nms7o 
                    break  
        if not consistent:
            print(f"\nRevising cell {cell}:")
            print(f"Before revision: domain = {self.domains[cell]}")
            self.domains[cell].remove(value)
            print(f"After revision: domain = {self.domains[cell]}")
            print(f"Removed value {value} due to constraint with neighbor {neighbor}")
            revised = True

        return revised


    def update_board_from_domains(self):
        for (r, c), domain in self.domains.items():
            if len(domain) == 1:
                self.board[r, c] = next(iter(domain))


    
    # def input_board_manually(self):
    #         print("Enter the Sudoku board row by row (use 0 for empty cells)")
    #         new_board = []
    #         for i in range(9):
    #             while True:
    #                 try:
    #                     row = input(f"Enter row {i + 1}: ").strip().split()
    #                     # Convert inputs to integers
    #                     row = [int(x) for x in row]
    #                     # Validate row length
    #                     if len(row) != 9:
    #                         print("Error: Please enter exactly 9 numbers")
    #                         continue
    #                     # Validate numbers are between 0 and 9
    #                     if not all(0 <= x <= 9 for x in row):
    #                         print("Error: Please enter numbers between 0 and 9")
    #                         continue
    #                     new_board.append(row)
    #                     break
    #                 except ValueError:
    #                     print("Error: Please enter valid numbers")
            
    #         self.board = np.array(new_board)
    #         return self.board


    def solve_with_arc_consistency(self):
        start_time = time.time()
        
        self.initialize_domains_and_neighbors()
        print("\nInitial domains:")
        for cell, domain in self.domains.items():
            if len(domain) > 1:  
                print(f"Cell {cell}: {domain}")

        print("\nStarting arc consistency check...")
        if not self.arc_consistency():
            end_time = time.time()
            print(f"\nArc consistency failed during initialization. No solution exists.")
            print(f"Time taken: {end_time - start_time:.3f} seconds")
            return False

        while True:
            print("\nUpdating board from domains...")
            updated = self.update_board_from_domains()
            
            print("\nCurrent board state:")
            self.print_board()
            
            if np.all(self.board != 0):
                end_time = time.time()
                print(f"\nBoard fully solved!")
                print(f"Time taken: {end_time - start_time:.3f} seconds")
                return True
            
            print("\nRechecking arc consistency...")
            if not self.arc_consistency():
                end_time = time.time()
                print(f"Arc consistency failed during solving process. No solution exists.")
                print(f"Time taken: {end_time - start_time:.3f} seconds")
                return False
            
            if not updated:
                end_time = time.time()
                print(f"No progress made during iteration. No solution exists.")
                print(f"Time taken: {end_time - start_time:.3f} seconds")
                return False




    def find_empty(self):
        for row in range(9):
            for col in range(9):
                if self.board[row, col] == 0:
                    return row, col
        return None

    def validnumber(self, row, column, num):
        if num in self.board[row, :]:
            return False
        if num in self.board[:, column]:
            return False
        small_row, small_column = row // 3, column // 3
        for r in range(small_row * 3, (small_row + 1) * 3):
            for c in range(small_column * 3, (small_column + 1) * 3):
                if self.board[r, c] == num:
                    return False
        return True

    def get_mrv_cell(self):
        min_remaining_values = float('inf')
        mrv_cell = None
        
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    domain = [n for n in range(1, 10) if self.validnumber(i, j, n)]
                    if len(domain) < min_remaining_values:
                        min_remaining_values = len(domain)
                        mrv_cell = (i, j, domain)
        
        return mrv_cell

    def get_lcv_ordered_values(self, row, col, domain):
        value_constraints = {}
        
        for value in domain:
            constraints = 0
            self.board[row][col] = value
            
            for j in range(9):
                if j != col and self.board[row][j] == 0:
                    constraints += sum(1 for n in range(1, 10) 
                                    if not self.validnumber(row, j, n))
            
            for i in range(9):
                if i != row and self.board[i][col] == 0:
                    constraints += sum(1 for n in range(1, 10) 
                                    if not self.validnumber(i, col, n))
            
            box_row, box_col = 3 * (row // 3), 3 * (col // 3)
            for i in range(box_row, box_row + 3):
                for j in range(box_col, box_col + 3):
                    if (i != row or j != col) and self.board[i][j] == 0:
                        constraints += sum(1 for n in range(1, 10) 
                                        if not self.validnumber(i, j, n))
            
            self.board[row][col] = 0
            value_constraints[value] = constraints
        
        return sorted(domain, key=lambda x: value_constraints[x])

    def solve_backtracking(self):
        start_time = time.time()
        result = self._solve_backtracking()
        end_time = time.time()
        print(f"\nBacktracking completed")
        print(f"Time taken: {end_time - start_time:.3f} seconds")
        return result

    def _solve_backtracking(self):
        mrv_cell = self.get_mrv_cell()
        if not mrv_cell:
            return True
        
        row, col, domain = mrv_cell
        ordered_values = self.get_lcv_ordered_values(row, col, domain)
        
        for num in ordered_values:
            if self.validnumber(row, col, num):
                self.board[row][col] = num
                if self._solve_backtracking():
                    return True
                self.board[row][col] = 0
        return False

    def print_board(self):
        for row in range(9):
            row_shape = []
            for col in range(9):
                num = self.board[row, col]
                if num != 0:
                    row_shape.append(str(num))
                else:
                    row_shape.append(".")
            print(" ".join(row_shape))


    def randomboard(self, type, difficulty="medium"):
        if type == 1:
            self.solve_backtracking()
       
        difficulty_levels = {
            "easy": 20,
            "medium": 40,
            "hard": 55
        }
        
        num_empty_cells = difficulty_levels.get(difficulty, 40)
        cells_to_empty = set()
        
        while len(cells_to_empty) < num_empty_cells:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            cells_to_empty.add((row, col))
        
        for row, col in cells_to_empty:
            self.board[row, col] = 0

        return self.board


# if __name__ == "__main__":
#     solver = Solver()
   
    # print ("enter mode")
    # type=int(input())
    # if type == 1:
    #     print("Show the board for Sudoku puzzle Without deleting:")
    #     solver.print_board()
    #     print("Generating a random Sudoku puzzle after deleting using random board:")
    #     solver.randomboard(type)
    #     solver.print_board()
    # else:
        
        
    #     solver.randomboard(type)
    #     print("Generating a random Sudoku puzzle after deleting using given board:")
    #     solver.print_board()


    # # Step 2: Solve the generated puzzle using arc consistency or backtracking
    # print("\nApplying Arc Consistency to solve the puzzle:")
    # solver.solve_with_arc_consistency()  # Apply Arc Consistency

    # if solver.find_empty()==None:
    #     print("\nThe puzzle is solved using Arc Consistency:")
    #     solver.print_board()
    # else:
    #     print("\nThe puzzle couldn't be solved with Arc Consistency. Applying Backtracking:")
    #     if solver.solve_backtracking():
    #         print("\nThe puzzle is solved using Backtracking:")
    #         solver.print_board()
    #     else:
    #         print("No solution exists for this puzzle.")

