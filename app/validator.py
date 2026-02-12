BAD_WORDS = ["damn", "shit", "idiot"]


def validate_transcript(text):

    if not text:
        return False

    for word in BAD_WORDS:
        if word in text.lower():
            return False

    if len(text.strip()) < 3:
        return False

    return True

def transcript_confidence(text):

    if not text:
        return 0

    words = len(text.split())

    if words < 3:
        return 40
    elif words < 8:
        return 70
    else:
        return 95
