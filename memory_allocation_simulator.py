"""
Memory Allocation Simulator
Algorithms: First Fit, Best Fit, Worst Fit
Model: Fixed partitions; one process per partition; no splitting.
"""

def allocate(strategy, partitions, processes):
    parts = [int(x) for x in partitions]
    requests = [int(x) for x in processes]

    if strategy not in ("first", "best", "worst"):
        raise ValueError("Strategy must be first, best, or worst.")
    if any(x <= 0 for x in parts + requests):
        raise ValueError("Partition and process sizes must be positive.")

    taken = [False] * len(parts)
    placements = []
    waiting = []

    for request in requests:
        fits = [
            i for i, size in enumerate(parts)
            if not taken[i] and size >= request
        ]

        if not fits:
            placements.append((request, None))
            waiting.append(request)
            continue

        if strategy == "first":
            index = fits[0]
        elif strategy == "best":
            index = min(fits, key=lambda i: (parts[i], i))
        else:
            index = max(fits, key=lambda i: (parts[i], -i))

        taken[index] = True
        placements.append((request, index))

    internal_fragmentation = sum(
        parts[index] - request
        for request, index in placements
        if index is not None
    )
    unused_partition_space = sum(
        parts[i] for i in range(len(parts)) if not taken[i]
    )

    return {
        "strategy": strategy,
        "placements": placements,
        "waiting": waiting,
        "allocated": len(requests) - len(waiting),
        "total": len(requests),
        "internal_fragmentation": internal_fragmentation,
        "unused_partition_space": unused_partition_space,
    }


def show_result(result, partitions):
    print(f"\n=== {result['strategy'].upper()} FIT ===")
    print(f"{'Process':<12}{'Partition':<18}{'Internal Frag.'}")
    print("-" * 48)

    for request, index in result["placements"]:
        if index is None:
            print(f"{request:<12}{'WAIT - No fit':<18}{'-'}")
        else:
            part_size = partitions[index]
            print(
                f"{request:<12}{'P' + str(index + 1) + ' (' + str(part_size) + ')':<18}"
                f"{part_size - request}"
            )

    print(f"Allocated: {result['allocated']}/{result['total']}")
    print(f"Total internal fragmentation: {result['internal_fragmentation']}")
    print(f"Unused partition space: {result['unused_partition_space']}")


def main():
    partitions = [100, 500, 200, 300, 600]
    processes = [212, 417, 112, 426]

    print("MEMORY ALLOCATION SIMULATOR")
    print("Memory partitions:", partitions)
    print("Process requests:", processes)

    results = []
    for strategy in ("first", "best", "worst"):
        result = allocate(strategy, partitions, processes)
        results.append(result)
        show_result(result, partitions)

    print("\nCOMPARISON")
    print(f"{'Algorithm':<12}{'Allocated':<12}{'Internal Frag.':<18}{'Unused Space'}")
    print("-" * 58)
    for result in results:
        print(
            f"{result['strategy'].title() + ' Fit':<12}"
            f"{str(result['allocated']) + '/' + str(result['total']):<12}"
            f"{result['internal_fragmentation']:<18}"
            f"{result['unused_partition_space']}"
        )


if __name__ == "__main__":
    main()
