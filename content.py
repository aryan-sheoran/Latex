from pylatex import Section, Subsection, Tabular, Figure

def add_introduction(doc, text):
    with doc.create(Section("Introduction")):
        doc.append(text)

def add_objective(doc, objective):
    with doc.create(Section("Objective")):
        doc.append(objective)

def add_components_table(doc, components):
    with doc.create(Section("Components Used")):
        with doc.create(Tabular("|c|c|c|")) as table:
            table.add_hline()
            table.add_row(("Component", "Quantity", "Purpose"))
            table.add_hline()
            for c in components:
                table.add_row(c)
                table.add_hline()

def add_image(doc, path, caption):
    with doc.create(Figure(position="h!")) as fig:
        fig.add_image(path, width="120px")
        fig.add_caption(caption)
