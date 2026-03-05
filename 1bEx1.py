def keyword_segmentation(user_query: str, dictionary: list[str]) -> list[str]:
    """
    Break a concatenated query into every valid keyword sequence.

    Args:
        user_query:  The unsegmented search phrase.
        dictionary:  Recognised marketing tokens.

    Returns:
        All valid segmentations separated by spaces.
    """
    word_set = set(dictionary)
    memo = {}

    def backtrack(remaining: str) -> list[str]:
        """Try each word as a leading prefix of *remaining*."""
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

user_query = "nepaltrekkingguide"
marketing_keywords_dictionary = ["nepal", "trekking", "guide", "nepaltrekking"]

print(keyword_segmentation(user_query, marketing_keywords_dictionary))
