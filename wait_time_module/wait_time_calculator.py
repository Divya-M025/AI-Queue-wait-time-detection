# wait_time_calculator.py

# Average service time per person (in minutes)
AVERAGE_SERVICE_TIME = 2

def calculate_wait_times(people_count):
    """
    Calculate estimated wait times for each person in the queue.

    :param people_count: Number of people detected in the queue
    :return: List of wait times for each person
    """
    wait_times = []
    for position in range(people_count):
        wait_time = position * AVERAGE_SERVICE_TIME
        wait_times.append(wait_time)
    return wait_times

# Example usage
if __name__ == "__main__":
    people_count = 5  # Example: 5 people
    wait_times = calculate_wait_times(people_count)
    print("Estimated wait times for each person:")
    for i, time in enumerate(wait_times):
        print(f"Person {i+1}: {time} minutes")
