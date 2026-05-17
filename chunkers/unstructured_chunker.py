from unstructured.partition.text import partition_text


def unstructured_chunking(text):
    try:
        elements = partition_text(text=text)

        chunks = [str(el) for el in elements if str(el).strip()]

        return chunks

    except Exception:
        return [text]