# # Queue is a linear data structure that stores items in a First In First Out (FIFO) manner. 
# # The item that is added first will be removed first. 
# # Queues are widely used in real-life scenarios, like ticket booking, or CPU task scheduling, 
# # where first-come, first-served rule is followed.


# 1. Using list - Inefficient
q = []
q.append('a')
q.append('b')
q.append('c')

print("Initial queue:", q)

print("Elements dequeued from queue:")
print(q.pop(0))
print(q.pop(0))
print(q.pop(0))

print("Queue after removing elements:", q)


# 2. Using collections.deque - Efficient
from collections import deque
q = deque()

q.append('a')
q.append('b')
q.append('c')
print("Initial queue:", q)

print("Elements dequeued from the queue:")
print(q.popleft())
print(q.popleft())
print(q.popleft())

print("Queue after removing elements:", q)



# 3. Using queue.Queue - Efficient and Thread Safe
# Python’s queue module provides a thread-safe FIFO queue. You can specify a maxsize. Key Methods are:

# put(item) / put_nowait(item) – Add an element.
# get() / get_nowait() – Remove an element.
# empty() – Check if the queue is empty.
# full() – Check if the queue is full.
# qsize() – Get current size of the queue.

from queue import Queue
q = Queue(maxsize=3)
print("Initial size:", q.qsize())

q.put('a')
q.put('b')
q.put('c')
print("Is full:", q.full())

print("Elements dequeued from the queue:")
print(q.get())
print(q.get())
print(q.get())
print("Is empty:", q.empty())

q.put(1)
print("Is empty:", q.empty())
print("Is full:", q.full())


