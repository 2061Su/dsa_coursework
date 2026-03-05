
from collections import defaultdict
def max_points_on_line(points: list[tuple[int, int]]) -> int:
    """
    Calculate how many coordinates are collinear at most.

    Args:
        points: Customer coordinates on a 2-D surface.

    Returns:
        Biggest collinear subset size.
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
customer_locations = [(1, 1), (3, 2), (5, 3), (4, 1), (2, 3), (1, 4)]
result = max_points_on_line(customer_locations)
print("Example 2 Output:", result)
