# Task 1

# It is necessary to develop a program that simulates the reception and processing of applications: 
# the program should automatically generate new applications (identified by a unique number or other data), 
# add them to the queue, and then sequentially remove them from the queue for "processing", 
# thus simulating the work of a service center.

# This pseudocode uses two main functions: generate_request(), 
# which generates new requests and adds them to the queue, and process_request(), 
# which processes requests by removing them from the queue. 
# The main loop of the program performs these functions, 
# simulating a constant flow of new requests and their processing.

from queue import Queue 
import random

# Create a queue of requests 
queue = Queue()

def generate_request() : 
    # Create a new request 
    request_id = random.randint(1000, 9999)
    # Add a request to the queue 
    queue.put(request_id)
    print(f"Generated request ID: {request_id}")

def process_request() : 
    if not queue.empty():
        resuest = queue.get()
        print(f"Processing request ID: {resuest}")
    else: 
        print("The queue is empty")

while True:
    proccess = input("Enter 'g' to generate a request, 'p' to process a request, or 'q' to quit: ")
    if proccess == 'g':
        generate_request()
    elif proccess == 'p':
        process_request()
    elif proccess == 'q':
        break