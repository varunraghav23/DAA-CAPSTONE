import time

def measure_runtime(function, *args, repeats=5):
    """Return average runtime in seconds over several repetitions."""
    times = []

    for _ in range(repeats):
        start = time.perf_counter()
        function(*args)
        end = time.perf_counter()
        times.append(end - start)

    return sum(times) / len(times)
