from template import create_document
from content import *
from config import OUTPUT_DIR

def main():
    data = {
        "title": "PDL Lab Report",
        "author": "Luffy",
        "institute": "IIIT Una",
        "intro": "This experiment demonstrates a flip-flop based digital system.",
        "objective": "To design and analyze a digital lock using flip-flops.",
        "components": [
            ("7474 IC", "2", "D Flip-Flop"),
            ("7408 IC", "1", "AND Gate"),
            ("LED", "2", "Indication")
        ]
    }

    doc = create_document(
        title=data["title"],
        author=data["author"],
        institute=data["institute"]
    )

    add_introduction(doc, data["intro"])
    add_objective(doc, data["objective"])
    add_components_table(doc, data["components"])
    add_image(doc, "assets/logo.png", "Institute Logo")

    doc.generate_pdf(
        f"{OUTPUT_DIR}/pdl_report",
        compiler="pdflatex",
        clean_tex=False
    )

if __name__ == "__main__":
    main()
