import re


def clean_text(text):

    text = text.lower()

    text = re.sub(
        r'[^a-zA-Z0-9 ]',
        '',
        text
    )

    return text


def plagiarism_percentage(
        original,
        submitted
):

    original = clean_text(
        original
    )

    submitted = clean_text(
        submitted
    )

    original_words = set(
        original.split()
    )

    submitted_words = submitted.split()

    matched = 0

    matched_words = []

    for word in submitted_words:

        if word in original_words:

            matched += 1

            matched_words.append(
                word
            )

    if len(submitted_words) == 0:

        return 0, []

    percentage = (
        matched /
        len(submitted_words)
    ) * 100

    return round(
        percentage,
        2
    ), matched_words


# Sample Test

if __name__ == "__main__":

    original_text = """
    Artificial Intelligence is changing the world.
    Machine Learning is a branch of AI.
    """

    submitted_text = """
    Artificial Intelligence is changing the world.
    Data Science is popular.
    """

    score, matches = plagiarism_percentage(
        original_text,
        submitted_text
    )

    print(
        "Plagiarism Percentage:",
        score,
        "%"
    )

    print(
        "Matched Words:"
    )

    print(matches)