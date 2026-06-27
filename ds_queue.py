# Deque in Python: https://drive.google.com/file/d/1stIUy-AMvboyplrp6gEZbq-aR64wW6y-/view?usp=sharing

from collections import deque

queue = deque([])

queue.append(10)
queue.append(20)
queue.append(30)
print(queue)  # deque([10, 20, 30])

queue.popleft()
print(queue)  # deque([20, 30])

# Check if queue is empty
if not queue:
    print("Queue is empty.")
