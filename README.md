# 🚀 Combinatorial Optimization & NP-Hard Problem Solvers

<p align="center">
  <b>A comprehensive collection of Python implementations exploring algorithmic complexity, exact optimization algorithms, constraint satisfaction, and local search heuristics.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.x-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/Category-Operations%20Research%20%2F%20Algorithms-orange.svg" alt="Category">
  <img src="https://img.shields.io/badge/Status-Active-success.svg" alt="Status">
</p>

---

## 📖 Table of Contents
1. [About the Project](#-about-the-project)
2. [Project Structure & File Breakdown](#-project-structure--file-breakdown)
3. [Core Mathematical Concepts & Algorithms](#-core-mathematical-concepts--algorithms)
   - [Traveling Salesman Problem (TSP)](#1-traveling-salesman-problem-tsp)
   - [Constraint Satisfaction (Partition Problem)](#2-constraint-satisfaction-partition-problem)
   - [Local Search Heuristics](#3-local-search--neighborhood-search)
   - [Algorithmic Complexity (KNN Variations)](#4-machine-learning--knn-variations)
4. [Complexity & Performance Overview](#-complexity--performance-overview)
5. [Getting Started & Installation](#-getting-started--installation)
6. [How to Run the Scripts](#-how-to-run-the-scripts)

---

## 🔬 About the Project

Many real-world engineering, logistics, and scheduling problems belong to the class of **NP-hard problems**. For these problems, finding an optimal solution using naive polynomial-time algorithms remains unknown. 

This repository serves as a practical sandbox and implementation toolkit for understanding how to tackle NP-hard problems using:
* **Exact Methods:** Guaranteeing the absolute global optimum via exhaustive search and intelligent pruning (**Branch and Bound**).
* **Constraint Satisfaction Techniques:** Exploring combinatorial solution spaces where feasible outputs must satisfy strict boolean conditions.
* **Heuristics & Local Search:** Utilizing neighborhood structures (Swap/Flip moves) to navigate complex search spaces efficiently when exact methods become intractable.

---

## 📂 Project Structure & File Breakdown

```text
├── BranchBoundTSP.py                   # Exact TSP solver using Branch and Bound (Pruned DFS + Lower Bounds)
├── BruteForceSatisfactionContraintes.py # Constraint satisfaction solver (Subset Sum / Partition Problem)
├── TSP.py                              # Naive Brute-Force TSP implementation for small graphs
├── tsp2.py                             # Optimized Brute-Force permutation exploration script
├── TspVoisinage.py                     # Local Search / Neighborhood Search (Swap heuristic) for TSP
├── partitionement.py                   # Core subset partitioning and combinatorics utilities
├── KNN.py                              # Base K-Nearest Neighbors implementation
├── KnnNlogK.py                         # Optimized K-Nearest Neighbors utilizing O(n log n) sorting
├── tsp_20_cities_matrix.csv            # Distance matrix dataset for benchmark testing (20 cities)
└── .vscode/                            # Workspace configurations
```
---
## 🧠 Core Mathematical Concepts & Algorithms

### 1. Traveling Salesman Problem (TSP)
Given a set of cities and the pairwise distances between them, the goal is to find the shortest possible route that visits each city exactly once and returns to the origin city.

* **Naive Brute Force (`TSP.py`, `tsp2.py`):** Explores all $n!$ possible permutations. It is mathematically exact but computationally intractable for large inputs ($n > 11$) due to combinatorial explosion.
* **Branch and Bound (`BranchBoundTSP.py`):** Combines a Depth-First Search (DFS) traversal with mathematical **Lower Bounds** (evaluating minimum outgoing edges). It dynamically calculates partial path costs and cuts (*prunes*) sub-optimal branches immediately if their lower bound exceeds the best-known solution, reducing execution time drastically for $n = 15$.

### 2. Constraint Satisfaction (Partition Problem)
* **(`BruteForceSatisfactionContraintes.py`, `partitionement.py`):** Implements a boolean product space exploration (`itertools.product`) to divide a numerical vector $A$ into two distinct sub-vectors $B$ and $C$ such that $\sum B = \sum C$, dealing directly with constraint validation without an explicit objective function.

### 3. Local Search & Neighborhood Search
* **(`TspVoisinage.py`):** Implements an iterative heuristic approach. Instead of exploring the entire search space, it starts from a random solution, explores its **neighborhood** (generated via random swap/flip operations), and accepts moves that strictly improve the objective function score over a fixed number of iterations (`Niter`).

### 4. Machine Learning & KNN Variations
* **(`KNN.py`, `KnnNlogK.py`):** Explores algorithmic complexity trade-offs in supervised learning by implementing K-Nearest Neighbors from scratch, comparing direct linear scans against optimized sorting techniques.

---

## 📊 Complexity & Performance Overview

| Algorithm / Approach | Problem Type | Time Complexity | Optimality Guarantee | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Brute Force Permutation** | TSP | $\mathcal{O}(n!)$ | **Exact** (Global Optimum) | Very small instances ($n \le 10$) |
| **Branch and Bound** | TSP | Worst-case $\mathcal{O}(n!)$, avg much faster | **Exact** (Global Optimum) | Medium instances ($n \le 20$) |
| **Local Search (Swap)** | TSP / Optimization | $\mathcal{O}(\text{Niter} \times n)$ | **Heuristic** (Local Optimum) | Large-scale real-world graphs |
| **Constraint Partitioning** | Constraint Satisfaction | $\mathcal{O}(2^n)$ | **Exact** | Small discrete subsets |
| **KNN (Sorting-based)** | Supervised Learning | $\mathcal{O}(n \log n)$ | **Exact** | Feature classification |

---

## 🛠️ Getting Started & Installation

Ensure you have **Python 3.x** installed on your machine. Clone the repository and install the required data manipulation libraries:

```bash
# Clone the repository
git clone [https://github.com/aya-nt/python-dsa-optimization.git](https://github.com/aya-nt/python-dsa-optimization.git)

# Navigate into the directory
cd python-dsa-optimization

# Install dependencies (pandas for matrix handling)
pip install pandas
```
## 💻 How to Run the Scripts

You can execute any algorithm directly via your terminal or command prompt:

### Running the Exact Branch & Bound TSP Solver:
```bash
python BranchBoundTSP.py
```

### Running the Local Search Heuristic:
```bash
python TspVoisinage.py
```

### Running the Constraint Partition Solver:
```bash
python BruteForceSatisfactionContraintes.py
```
