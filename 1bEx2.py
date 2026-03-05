def keyword_segmentation(user_query: str, dictionary: list[str]) -> list[str]:
    """
    List every way to partition *user_query* into *dictionary* words.

    Args:
        user_query:  Concatenated marketing search text.
        dictionary:  Approved keyword tokens.

    Returns:
        Each valid segmentation as a space-joined string.
    """
    word_set = set(dictionary)
    memo = {}

    def backtrack(remaining: str) -> list[str]:
        """Recursive prefix-matching decomposition."""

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
user_query = "visitkathmandunepal"
marketing_keywords_dictionary = [
    "visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"
]
print(keyword_segmentation(user_query, marketing_keywords_dictionary))
