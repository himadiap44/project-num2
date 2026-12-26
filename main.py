import random
import time
import matplotlib.pyplot as plt


def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


def merge_sort(a):
    if len(a) <= 1:
        return a

    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]


def quick_sort(a):
    if len(a) <= 1:
        return a

    pivot = a[len(a) // 2]

    left = [x for x in a if x < pivot]
    middle = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


def main():
    sizes = [1000, 10000, 100000]
    cases = ["Sorted", "Reversed", "Random"]

    algorithms = {
        "Insertion": insertion_sort,
        "Merge": merge_sort,
        "Quick": quick_sort,
        "Python sorted": sorted
    }

    results = {
        case: {name: [] for name in algorithms}
        for case in cases
    }

    random.seed(42)

    for n in sizes:
        data = {
            "Sorted": list(range(n)),
            "Reversed": list(range(n, 0, -1)),
            "Random": random.sample(range(n), n)
        }

        for case in cases:
            for name, sort in algorithms.items():
                # كل خوارزمية بتشتغل على نسخة من نفس البيانات
                a = data[case].copy()

                start = time.perf_counter()
                output = sort(a)
                elapsed = time.perf_counter() - start

                # التأكد إن الترتيب صحيح
                assert output == sorted(data[case])

                results[case][name].append(elapsed)

                print(
                    f"n={n:6} | {case:8} | "
                    f"{name:13} | {elapsed:.6f} s",
                    flush=True
                )

    # رسم بياني لكل نوع من البيانات
    for case in cases:
        plt.figure()

        for name in algorithms:
            plt.plot(
                sizes,
                results[case][name],
                marker="o",
                label=name
            )

        plt.xscale("log")
        plt.yscale("log")
        plt.xticks(sizes, ["1,000", "10,000", "100,000"])
        plt.xlabel("Number of elements (n)")
        plt.ylabel("Time (seconds, log scale)")
        plt.title("Sorting Benchmark - " + case)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()

        plt.savefig("benchmark_" + case.lower() + ".png")

    plt.show()


if __name__ == "__main__":
    main()
