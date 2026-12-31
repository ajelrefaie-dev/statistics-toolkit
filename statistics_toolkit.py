"""Calculate descriptive statistics from a list of numeric values."""
from math import sqrt

def validate(values):
    numbers = [float(x) for x in values]
    if not numbers:
        raise ValueError("Enter at least one number.")
    return numbers

def mean(data):
    return sum(data) / len(data)

def median(data):
    ordered = sorted(data)
    n = len(ordered)
    mid = n // 2
    return ordered[mid] if n % 2 else (ordered[mid - 1] + ordered[mid]) / 2

def modes(data):
    counts = {x: data.count(x) for x in set(data)}
    highest = max(counts.values())
    return sorted([x for x, count in counts.items() if count == highest]) if highest > 1 else []

def variance(data):
    avg = mean(data)
    return sum((x - avg) ** 2 for x in data) / len(data)

def summarize(values):
    data = validate(values)
    return {
        "count": len(data), "minimum": min(data), "maximum": max(data),
        "mean": mean(data), "median": median(data), "mode": modes(data),
        "population_variance": variance(data),
        "population_std_dev": sqrt(variance(data)),
        "range": max(data) - min(data),
    }

def main():
    print("STATISTICS TOOLKIT")
    raw = input("Enter numbers separated by commas: ")
    try:
        result = summarize(raw.split(","))
        print("\nDESCRIPTIVE SUMMARY")
        for key, value in result.items():
            print(f"{key.replace('_', ' ').title():24}: {value}")
    except ValueError as error:
        print(f"Input error: {error}")

if __name__ == "__main__":
    main()
