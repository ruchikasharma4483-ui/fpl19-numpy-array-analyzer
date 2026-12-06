# FPL19: NumPy Array Analyzer

A Python program using NumPy to compute summary statistics, slice odd indices, and apply vectorized addition on an integer array.

## Usage

```bash
pip install -r requirements.txt
python array_analyzer.py


@'
# FPL19: NumPy Array Analyzer

A Python program using NumPy to compute summary statistics, slice odd indices, and apply vectorized addition on an integer array.

## Input Format
- Line 1: Integer `n` (2 <= n <= 100)
- Line 2: `n` space-separated integers

## Sample Input / Output Pairs

### Sample 1 (Positive Integers)
Input:
4
10 20 30 40

Output:
Max: 40
Min: 10
Mean: 25.00
Odd Index Elements: [20, 40]
Plus 5: [15, 25, 35, 45]

### Sample 2 (Negative Numbers & Zero)
Input:
5
-5 0 12 -2 5

Output:
Max: 12
Min: -5
Mean: 2.00
Odd Index Elements: [0, -2]
Plus 5: [0, 5, 17, 3, 10]

### Sample 3 (Negative Integers)
Input:
3
-10 -4 -7

Output:
Max: -4
Min: -10
Mean: -7.00
Odd Index Elements: [-4]
Plus 5: [-5, 1, -2]
