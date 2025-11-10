import heapq

def banner(nums):
    # Filter out non-positive numbers
    positive_nums = [num for num in nums if num > 0]
    
    # If no positive numbers, return None
    if not positive_nums:
        return None

    def calculate_cost(sections, is_max=False):
        # Create a heap (min-heap by default, max-heap if is_max is True)
        heap = [-x for x in sections] if is_max else sections[:]
        heapq.heapify(heap)
        
        total_cost = 0
        while len(heap) > 1:
            # Pop the two smallest (or largest) elements
            first = heapq.heappop(heap)
            second = heapq.heappop(heap)
            
            # Calculate the cost of combining these elements
            cost = abs(first) + abs(second)
            total_cost += cost
            
            # Push the combined cost back into the heap
            heapq.heappush(heap, -cost if is_max else cost)
        
        return total_cost

    # Calculate both minimum and maximum costs
    min_cost = calculate_cost(positive_nums)
    max_cost = calculate_cost(positive_nums, is_max=True)
    
    return (min_cost, max_cost)

if __name__ == "__main__":
    # Read input and convert to list of integers
    nums = list(map(int, input().split()))
    
    # Calculate the result
    outcome = banner(nums)
    
    # Print the result
    print(outcome)