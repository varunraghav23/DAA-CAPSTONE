def merge_sort(parcels):
    """Sort parcels by priority descending, then deadline ascending."""
    if len(parcels) <= 1:
        return parcels[:]

    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        a, b = left[i], right[j]
        a_key = (-a["priority"], a["deadline"])
        b_key = (-b["priority"], b["deadline"])

        if a_key <= b_key:
            result.append(a)
            i += 1
        else:
            result.append(b)
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
