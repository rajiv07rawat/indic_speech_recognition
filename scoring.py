import jiwer

def reading_score(expected: str, spoken: str):

    transform = jiwer.Compose([
        jiwer.ToLowerCase(),
        jiwer.RemovePunctuation(),
        jiwer.RemoveMultipleSpaces(),
        jiwer.Strip()
    ])

    expected_clean = transform(expected)
    spoken_clean = transform(spoken)

    # New jiwer API
    output = jiwer.process_words(expected_clean, spoken_clean)

    wer = output.wer
    subs = output.substitutions
    dels = output.deletions
    ins = output.insertions

    accuracy = (1 - wer) * 100

    return {
        "accuracy_percent": round(accuracy, 2),
        "word_errors": subs,
        "missing_words": dels,
        "extra_words": ins
    }
