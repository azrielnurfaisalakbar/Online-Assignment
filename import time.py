import time
import os
from concurrent.futures import ProcessPoolExecutor, as_completed


# Simulasi pekerjaan
def process_task(task_id, duration):
    pid = os.getpid()

    print(f"Task-{task_id} dimulai "
          f"(durasi: {duration}s) oleh PID {pid}")

    time.sleep(duration)

    return task_id, duration, pid


if __name__ == "__main__":

    tasks = [2, 5, 1, 8, 3, 6, 4, 2]
    workers = 4

    total_workload = sum(tasks)
    optimal_time = total_workload / workers

    print("=" * 50)
    print("DYNAMIC LOAD DISTRIBUTION")
    print("=" * 50)

    print(f"Jumlah worker        : {workers}")
    print(f"Total workload       : {total_workload} detik")
    print(f"Expected optimal time: {optimal_time:.2f} detik")
    print()

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=workers) as executor:

        futures = {
            executor.submit(process_task, i + 1, duration): i
            for i, duration in enumerate(tasks)
        }

        for future in as_completed(futures):

            task_id, duration, pid = future.result()

            print(
                f"✓ Task-{task_id} selesai "
                f"(durasi: {duration}s) oleh PID {pid}"
            )

    end = time.perf_counter()

    actual_time = end - start
    efficiency = (optimal_time / actual_time) * 100

    print("\n" + "=" * 50)
    print(f"Actual execution time : {actual_time:.2f} detik")
    print(f"Load balance efficiency: {efficiency:.2f}%")
    print("=" * 50)