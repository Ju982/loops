# 1) Print numbers from 1 to 10 using a for loop
print("1. Numbers from 1 to 10:")
for i in range(1, 11):
    print(i, end=' ')
print("\n")

# 2) Print the multiplication table of a given number using a while loop
def multiplication_table(n):
    print(f"2. Multiplication table for {n}:")
    i = 1
    while i <= 10:
        print(f"{n} x {i} = {n * i}")
        i += 1
    print()

multiplication_table(5)

# 3) Print a pyramid pattern using *
def print_pyramid(n):
    print(f"3. Pyramid pattern with {n} rows:")
    for i in range(1, n+1):
        print('*' * i)
    print()

print_pyramid(3)

# 4) Find all prime numbers up to a given number
def find_primes(limit):
    print(f"4. Prime numbers up to {limit}:")
    primes = []
    for num in range(2, limit + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    print(primes)
    print()

find_primes(20)

# 6) Recursive function to compute factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print("6. Factorial of 5:", factorial(5))
print()

# 7) Function that accepts any number of arguments and returns their sum
def sum_all(*args):
    return sum(args)

print("7. Sum of 1, 2, 3, 4, 5:", sum_all(1, 2, 3, 4, 5))
print()

# 8) Loop that prints numbers from 1 to 10 but skips 5 using continue
print("8. Numbers 1-10 skipping 5:")
for i in range(1, 11):
    if i == 5:
        continue
    print(i, end=' ')
print("\n")

# 9) Loop that stops when it encounters the number 7 using break
print("9. Count until 7:")
for i in range(1, 11):
    print(i, end=' ')
    if i == 7:
        break
print("\n")

# 10) Solve the Tower of Hanoi problem recursively
def tower_of_hanoi(n, source, auxiliary, target):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n-1, source, target, auxiliary)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n-1, auxiliary, source, target)

print("10. Tower of Hanoi solution for 3 disks:")
tower_of_hanoi(3, 'A', 'B', 'C')
print()

# 11) Simulate a tic-tac-toe game
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False

def is_board_full(board):
    for row in board:
        if ' ' in row:
            return False
    return True

def tic_tac_toe():
    print("11. Tic-Tac-Toe Game:")
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'
    
    while True:
        print_board(board)
        print(f"Player {current_player}'s turn")
        
        # Get valid move
        while True:
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))
                if 0 <= row <= 2 and 0 <= col <= 2 and board[row][col] == ' ':
                    break
                else:
                    print("Invalid move. Try again.")
            except ValueError:
                print("Please enter numbers only.")
        
        # Make move
        board[row][col] = current_player
        
        # Check for winner
        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break
        
        # Check for tie
        if is_board_full(board):
            print_board(board)
            print("It's a tie!")
            break
        
        # Switch player
        current_player = 'O' if current_player == 'X' else 'X'

# Uncomment the next line to play Tic-Tac-Toe
# tic_tac_toe()

# Instead of playing, let's show a sample game
print("11. Tic-Tac-Toe sample game (X wins):")
sample_board = [['X', 'O', ' '],
                ['O', 'X', 'O'],
                [' ', ' ', 'X']]
print_board(sample_board)
print("Player X wins!")