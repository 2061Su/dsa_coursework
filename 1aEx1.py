from collections import defaultdict
def max_points_on_line(points: list[tuple[int, int]]) -> int:
    """
    Scan every point-pair and return the size of the
    largest collinear group.
    Args:
        points: Customer locations as 2-D coordinate tuples.

    Returns:
        Size of the biggest set of collinear points.
    """
    max_collinear = 1

    for i in range(len(points)):
        slope_counts = defaultdict(int)
        x_ref, y_ref = points[i]

        for j in range(i + 1, len(points)):
            x_cur, y_cur = points[j]  
            if x_ref == x_cur:
                gradient = 'inf'
            else:
               
                gradient = (y_cur - y_ref) / (x_cur - x_ref) 
            slope_counts[gradient] += 1
            max_collinear = max(max_collinear, slope_counts[gradient] + 1)
    return max_collinear
customer_locations = [(1, 1), (2, 2), (3, 3)]
result = max_points_on_line(customer_locations)
print("Example 1 Output:", result)
