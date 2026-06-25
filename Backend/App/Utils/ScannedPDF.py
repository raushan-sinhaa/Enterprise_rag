from pdf2image import (
    convert_from_path
)

from Utils.OCR import (
    extract_text_from_image
)


def extract_scanned_pdf(
        pdf_path
):

    pages = convert_from_path(
        pdf_path
    )

    full_text = ""

    for i, page in enumerate(
            pages
    ):

        image_path = (
            f"temp_page_{i}.png"
        )

        page.save(
            image_path,
            "PNG"
        )

        full_text += (
            extract_text_from_image(
                image_path
            )
        )

    return full_text



