from fpdf import FPDF

class Shirtificate(FPDF):
    def header(self):
        # Set font and title
        self.set_font("Helvetica", "B", 24)
        self.cell(0, 20, "CS50 Shirtificate", align="C", ln=True)

def main():
    name = input("Name: ")
    generate_shirtificate(name)

def generate_shirtificate(name):
    pdf = Shirtificate(orientation="P", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    # Add shirt image (centered)
    pdf.image("shirtificate.png", x=25, y=80, w=160)

    # Overlay name text in white
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(0, 140)
    pdf.cell(210, 10, f"{name} took CS50", align="C")

    # Save PDF
    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()
