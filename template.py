from pylatex import Document, Package, Command
from pylatex.utils import NoEscape
from config import *

def create_document(title, author, institute):
    doc = Document(
        documentclass=DOCUMENT_CLASS,
        document_options=DOCUMENT_OPTIONS
    )


    doc.packages.append(Package("geometry", options=f"margin={MARGIN}"))
    doc.packages.append(Package(FONT_PACKAGE))
    doc.packages.append(Package("setspace"))
    doc.packages.append(Package("graphicx"))
    doc.packages.append(Package("fancyhdr"))


    doc.preamble.append(NoEscape(r"""
    \pagestyle{fancy}
    \fancyhead[L]{""" + institute + r"""}
    \fancyhead[R]{""" + title + r"""}
    \fancyfoot[C]{\thepage}
    """))


    doc.preamble.append(Command("title", title))
    doc.preamble.append(Command("author", author))
    doc.preamble.append(Command("date", NoEscape(r"\today")))

    doc.append(NoEscape(r"\maketitle"))
    doc.append(NoEscape(r"\onehalfspacing"))

    return doc
