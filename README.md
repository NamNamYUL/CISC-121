Demo video: https://youtu.be/PJq4Mykm\_Ik



Sorting \& Queens Lab

An interactive Gradio app that lets you watch algorithms work, one step at a time.

Features

Sorting Visualizer: Bubble, Selection, Insertion, Merge and Quick sort drawn as bars. Pick the kind of data (random, nearly sorted, reversed, few unique values) and the size, then drag the Step slider to replay every comparison and swap. Each run also reports the number of comparisons and moves, so you can compare algorithms.

N-Queens (Backtracking): See the solver place queens on a chess board, hit dead ends, and backtrack.



Python concepts used

Functions, loops, conditions, lists, 2D lists (the chess board), dictionaries (counters), recursion (merge sort, quick sort, N-Queens), backtracking, quadratic and recursive sorting, counting operations for algorithm efficiency, tests with `assert`, and docstrings.



Installation and running

put all the files into a folder and in the terminal run the following



python -m pip install -r requirements.txt

python app.py



Open the local link Gradio prints



Lessons Learned

Recording a snapshot at each step made the visualization simple to build.

Counting comparisons and moves showed the difference between O(n²) and O(n log n).

Stepping through N-Queens made recursion and backtracking easier to understand.

Keeping the algorithms separate from the interface made them easier to test.



Opportunities

Add more algorithms, such as Shell Sort and Heap Sort.

Add auto-play for the animations.

Allow users to enter their own list of numbers.

Add a mode that finds all N-Queens solutions.



Wins

All five sorting algorithms work and can be replayed step by step.

The N-Queens solver shows each placement and backtrack.

