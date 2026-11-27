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
