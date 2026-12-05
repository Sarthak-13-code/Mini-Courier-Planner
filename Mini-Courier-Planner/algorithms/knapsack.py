from data_loader import load_parcels, VEHICLE_CAPACITY
from algorithms.sorting import merge_sort


# 0/1 Knapsack using Dynamic Programming
def knapsack(parcels, capacity):

    n = len(parcels)

    # Create DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1].weight
        value = parcels[i - 1].value

        for w in range(capacity + 1):

            if weight <= w:

                dp[i][w] = max(
                    dp[i - 1][w],
                    value + dp[i - 1][w - weight]
                )

            else:

                dp[i][w] = dp[i - 1][w]

    # Backtrack to identify selected parcels
    selected = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):

        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:

            parcel = parcels[i - 1]

            selected.append(parcel)

            remaining_capacity -= parcel.weight

    selected.reverse()

    return selected, dp[n][capacity], dp


# Display Knapsack results
def display_knapsack_results(parcels, selected, max_value, capacity):

    total_weight = sum(p.weight for p in selected)

    selected_ids = {p.parcel_id for p in selected}

    rejected = [
        p for p in parcels
        if p.parcel_id not in selected_ids
    ]

    print("\n" + "=" * 65)
    print("           0/1 KNAPSACK - OPTIMAL PARCEL SELECTION")
    print("=" * 65)

    print("Vehicle capacity:", capacity, "kg")
    print("Available parcels:", len(parcels))

    print("\nSELECTED PARCELS")
    print("-" * 65)

    print(f"{'ID':<10}{'Weight':<12}{'Value':<12}"
          f"{'Deadline':<15}{'Destination':<15}")

    print("-" * 65)

    for p in selected:

        print(f"{p.parcel_id:<10}{p.weight:<12}{p.value:<12}"
              f"{p.deadline:<15}{p.destination:<15}")

    print("-" * 65)

    print("\nRejected parcels:")
    print(", ".join(p.parcel_id for p in rejected) or "None")

    print("\nOPTIMIZATION SUMMARY")
    print("-" * 65)

    print("Selected parcels:", len(selected))
    print("Rejected parcels:", len(rejected))
    print("Total selected weight:", total_weight, "kg")
    print("Maximum delivery value:", max_value)
    print("Remaining capacity:", capacity - total_weight, "kg")

    utilization = (total_weight / capacity * 100) if capacity else 0

    print(f"Vehicle utilization: {utilization:.2f}%")

    print("\nAlgorithm: 0/1 Knapsack")
    print("Approach: Dynamic Programming")
    print("Time Complexity: O(n * W)")
    print("Space Complexity: O(n * W)")
    print("n = Number of parcels")
    print("W = Vehicle capacity")

    print("\n0/1 Knapsack completed successfully!")


if __name__ == "__main__":

    parcels = load_parcels()

    sorted_parcels = merge_sort(parcels)

    selected, max_value, dp_table = knapsack(
        sorted_parcels,
        VEHICLE_CAPACITY
    )

    display_knapsack_results(
        sorted_parcels,
        selected,
        max_value,
        VEHICLE_CAPACITY
    )
