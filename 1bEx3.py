def keyword_segmentation(user_query: str, dictionary: list[str]) -> list[str]:
    """
    Try to split *user_query* into dictionary words.
    Returns [] when no full segmentation exists.

    Args:
        user_query:  Search query to decompose.
        dictionary:  Available marketing keywords.

    Returns:
        Valid segmentations (empty when none found).
    """
    word_set = set(dictionary)
    memo = {}
    def backtrack(remaining: str) -> list[str]:
        """Attempt prefix matches; returns [] when stuck."""
        if remaining in memo:
            return memo[remaining]
        if remaining == "":
            return [""]
        segmentations = []
        for word in word_set:
            if remaining.startswith(word):
                suffix = remaining[len(word):]
                sub_results = backtrack(suffix)
                for segment in sub_results:
                    if segment:
                        segmentations.append(word + " " + segment)
                    else:
                        segmentations.append(word)
        memo[remaining] = segmentations
        return segmentations

    return backtrack(user_query)
user_query = "everesthikingtrail"
marketing_keywords_dictionary = ["everest", "hiking", "trek"]
print(keyword_segmentation(user_query, marketing_keywords_dictionary))
