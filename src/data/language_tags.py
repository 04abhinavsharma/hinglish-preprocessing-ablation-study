"""LID span-to-tag helpers transcribed from the E2 notebook."""
LANGUAGE_TAGS = {
    "HI": "<HI>",
    "EN": "<EN>",
    "NE": "<NE>",
    "OT": "<OT>",
}


def add_language_tags(text, predictions, id2label=None):
    text = str(text)
    valid_spans = []

    for pred in predictions:
        start, end = pred.get("start"), pred.get("end")
        if start is None or end is None:
            continue

        label = str(
            pred.get("entity_group", pred.get("entity", ""))
        ).upper()

        if label.startswith("LABEL_") and id2label is not None:
            label_id = int(label.split("_")[-1])
            label = str(id2label[label_id]).upper()

        if label.startswith(("B-", "I-")):
            label = label[2:]

        if label not in LANGUAGE_TAGS:
            continue

        start, end = int(start), int(end)
        if start < 0 or end > len(text) or start >= end:
            continue

        valid_spans.append((start, end, label))

    valid_spans.sort(key=lambda x: (x[0], x[1]))

    output, cursor = [], 0
    for start, end, label in valid_spans:
        if start < cursor:
            continue
        output.append(text[cursor:start])
        output.append(" " + LANGUAGE_TAGS[label] + " ")
        output.append(text[start:end])
        cursor = end

    output.append(text[cursor:])
    return "".join(output)
