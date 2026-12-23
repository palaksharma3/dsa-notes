import os

docs_dir = "docs"

#exist_ok means create the dir only if it doesn't exist, otherwise skip it
os.makedirs(docs_dir, exist_ok=True)

topics = {
    "01-basics.md": ("1. Basics", [
        "What is DSA",
        "Time Complexity",
        "Space Complexity",
        "Recursion Basics",
    ]),
    "02-arrays.md": ("2. Arrays", [
        "Traversal",
        "Insertion / Deletion",
        "Prefix Sum",
        "Kadane’s Algorithm",
        "Sliding Window",
    ]),
    "03-strings.md": ("3. Strings", [
        "String Manipulation",
        "Pattern Matching (Naive, KMP, Rabin-Karp)",
        "Palindromes",
        "Anagrams",
    ]),
    "04-linked-list.md": ("4. Linked List", [
        "Singly Linked List",
        "Doubly Linked List",
        "Circular Linked List",
        "Reverse Linked List",
        "Cycle Detection (Floyd’s Algorithm)",
    ]),
    "05-stack.md": ("5. Stack", [
        "LIFO Concept",
        "Implementation (Array / LL)",
        "Infix / Postfix / Prefix",
        "Balanced Parentheses",
        "Monotonic Stack",
    ]),
    "06-queue.md": ("6. Queue", [
        "FIFO Concept",
        "Simple Queue",
        "Circular Queue",
        "Deque",
        "Priority Queue (Heap)",
    ]),
    "07-hashing.md": ("7. Hashing", [
        "Hash Functions",
        "Collision Handling (Chaining & Open Addressing)",
        "HashMap / HashSet",
        "Frequency Counting",
    ]),
    "08-trees.md": ("8. Trees", [
        "Binary Tree",
        "Binary Search Tree (BST)",
        "Tree Traversals (Inorder, Preorder, Postorder)",
        "Height / Depth",
        "Lowest Common Ancestor (LCA)",
    ]),
    "09-binary-search.md": ("9. Binary Search", [
        "Classic Binary Search",
        "Search in Rotated Array",
        "Lower Bound / Upper Bound",
        "Binary Search on Answer",
    ]),
    "10-heaps.md": ("10. Heaps", [
        "Min Heap",
        "Max Heap",
        "Heap Operations",
        "Top K Elements",
    ]),
    "11-graphs.md": ("11. Graphs", [
        "Representation (Adj List / Matrix)",
        "BFS (Breadth First Search)",
        "DFS (Depth First Search)",
        "Cycle Detection",
        "Topological Sort",
        "Shortest Path (Dijkstra & Bellman-Ford)",
    ]),
    "12-greedy-algorithms.md": ("12. Greedy Algorithms", [
        "Activity Selection",
        "Huffman Coding",
        "Fractional Knapsack",
        "Interval Problems",
    ]),
    "13-dynamic-programming.md": ("13. Dynamic Programming", [
        "Memoization",
        "Tabulation",
        "0/1 Knapsack",
        "Longest Common Subsequence",
        "Longest Increasing Subsequence",
        "DP on Grids / Trees",
    ]),
    "14-backtracking.md": ("14. Backtracking", [
        "Subsets",
        "Permutations",
        "N-Queens",
        "Sudoku Solver",
    ]),
    "15-bit-manipulation.md": ("15. Bit Manipulation", [
        "AND, OR, XOR",
        "Bit Masking",
        "Set / Unset Bits",
        "Power of Two",
    ]),
    "16-advanced-topics.md": ("16. Advanced Topics", [
        "Trie",
        "Segment Tree",
        "Fenwick Tree (BIT)",
        "Disjoint Set (Union-Find)",
        "KMP / Z Algorithm",
    ]),
    "17-problem-solving-patterns.md": ("17. Problem Solving Patterns", [
        "Two Pointers",
        "Sliding Window",
        "Fast & Slow Pointers",
        "Divide & Conquer",
        "Meet in the Middle",
    ]),
    "18-real-world-applications.md": ("18. Real-World Applications", [
        "Search Engines",
        "Recommendation Systems",
        "Navigation Systems (Maps)",
        "Social Networks",
        "Game Development",
    ]),
}

for filename, (title, subtopics) in topics.items():
    filepath = os.path.join(docs_dir, filename)
    if os.path.exists(filepath):
        print(f"Skipped (already exists): {filepath}")
        continue

    lines = [f"#{title}\n"]
    for sub in subtopics:
        lines.append(f"\n## {sub}\n\n*Notes coming soon...*\n")

    with open(filepath, "w",encoding="utf-8") as f:
        f.writelines(lines)
    print(f"Created: {filepath}")