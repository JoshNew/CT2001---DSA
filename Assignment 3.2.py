def transmission_time(queueD, index):
    Priority_Queue = list(enumerate(queueD))  # Keep track of original indices
    time = 0
    
    while True:
        current_packet = Priority_Queue.pop(0)
        
        # Check if there's any higher priority packet in the queue
        if any(packet[1] > current_packet[1] for packet in Priority_Queue):
            Priority_Queue.append(current_packet)
        else:
            time += 1
            if current_packet[0] == index:
                return time

# Input processing
L = input()
queueD = list(map(int, L.split()))  # priority of each packet in the queue
my_packet_index = int(input())  # The index of your packet

# Calculate and print the result
time = transmission_time(queueD, my_packet_index)
print(time)

