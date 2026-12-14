
from pypdf import PdfReader


def extract_text_from_pdf(file):
    """Extract text from all readable PDF pages."""

    try:
        reader = PdfReader(file)
        pages = []

        for page_number, page in enumerate(reader.pages, start=1):
            content = page.extract_text()

            if content and content.strip():
                pages.append(
                    f"[Page {page_number}]\n{content}"
                )

        text = "\n\n".join(pages)

        if not text.strip():
            raise ValueError(
                "No readable text found. "
                "The PDF may be scanned or image-based."
            )

        return text

    except ValueError:
        raise
    except Exception as error:
        raise ValueError(f"PDF processing failed: {error}")


def extract_text_from_txt(file):
    """Extract text from a TXT file."""

    try:
        text = file.getvalue().decode("utf-8-sig")

        if not text.strip():
            raise ValueError("The TXT file is empty.")

        return text

    except UnicodeDecodeError:
        raise ValueError("Please upload a UTF-8 encoded TXT file.")


def process_document(file):
    """Identify file type and extract its contents."""

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        return extract_text_from_pdf(file)

    if filename.endswith(".txt"):
        return extract_text_from_txt(file)

    raise ValueError("Only PDF and TXT files are supported.")
