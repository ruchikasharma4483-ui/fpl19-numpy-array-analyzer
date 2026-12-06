import numpy as np


def analyze_array(arr: np.ndarray) -> None:
    print(f"Max: {np.max(arr)}")
    print(f"Min: {np.min(arr)}")
    print(f"Mean: {np.mean(arr):.2f}")
    print(f"Odd Index Elements: {arr[1::2].tolist()}")
    print(f"Plus 5: {(arr + 5).tolist()}")


def main() -> None:
    n = int(input().strip())
    values = list(map(int, input().strip().split()))
    if len(values) != n:
        raise ValueError(f"Expected {n} integers, got {len(values)}")

    arr = np.array(values, dtype=int)
    analyze_array(arr)


if __name__ == "__main__":
    main()
