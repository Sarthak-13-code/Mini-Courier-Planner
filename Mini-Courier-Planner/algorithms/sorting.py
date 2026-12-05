from data_loader import load_parcels, display_parcels


# Define parcel sorting criteria
def priority_key(parcel):
    return (parcel.deadline, -parcel.value)


# Recursive Merge Sort
def merge_sort(parcels):

    if len(parcels) <= 1:
        return parcels.copy()

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


# Merge two sorted lists
def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if priority_key(left[i]) <= priority_key(right[j]):
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Display sorting results
def display_sorting_results(original, sorted_parcels):

    print("\n" + "=" * 65)
    print("              MERGE SORT - PARCEL PRIORITIZATION")
    print("=" * 65)

    print("\nSorting Criteria:")
    print("1. Deadline in ascending order")
    print("2. Delivery value in descending order")

    print("\nOriginal Parcel Order:")
    print(" -> ".join(p.parcel_id for p in original))

    print("\nSorted Parcel Order:")
    print(" -> ".join(p.parcel_id for p in sorted_parcels))

    display_parcels(sorted_parcels)

    print("\nAlgorithm: Merge Sort")
    print("Approach: Divide and Conquer")
    print("Time Complexity: O(n log n)")
    print("Space Complexity: O(n)")
    print("Stable Sorting: Yes")

    print("\nMerge Sort completed successfully!")


if __name__ == "__main__":

    parcels = load_parcels()

    sorted_parcels = merge_sort(parcels)

    display_sorting_results(parcels, sorted_parcels)
