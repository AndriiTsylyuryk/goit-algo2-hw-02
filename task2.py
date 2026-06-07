from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    jobs = sorted(
        [PrintJob(**j) for j in print_jobs],
        key=lambda j: j.priority
    )
    printer = PrinterConstraints(**constraints)

    print_order = []
    total_time = 0
    i = 0

    while i < len(jobs):
        batch_volume = 0.0
        batch_count = 0
        batch_time = 0
        batch_jobs = []

        while i < len(jobs):
            job = jobs[i]
            if (batch_volume + job.volume <= printer.max_volume
                    and batch_count + 1 <= printer.max_items):
                batch_volume += job.volume
                batch_count += 1
                batch_time = max(batch_time, job.print_time)
                batch_jobs.append(job)
                i += 1
            else:
                break

        for job in batch_jobs:
            print_order.append(job.id)
        total_time += batch_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Test 1 (same priority):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Print order: {result1['print_order']}")
    print(f"Total time: {result1['total_time']} min")

    print("\nTest 2 (different priorities):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Print order: {result2['print_order']}")
    print(f"Total time: {result2['total_time']} min")

    print("\nTest 3 (volume limit exceeded):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Print order: {result3['print_order']}")
    print(f"Total time: {result3['total_time']} min")


if __name__ == "__main__":
    test_printing_optimization()
