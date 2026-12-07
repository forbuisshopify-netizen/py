"""python script22.py ქმნის რეცეპტის მარტივ და CSS-ით გაფორმებულ გვერდებს."""
from pathlib import Path

HTML = """<!DOCTYPE html>
<html lang="ka">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>კარტოფილის პიურე</title>
</head>
<body>
  <header>
    <h1>კარტოფილის პიურე</h1>
    <p>მომზადების დრო: <strong>30</strong> წუთი · პორცია: <strong>4</strong></p>
  </header>
  <main>
    <section>
      <h2>ინგრედიენტები</h2>
      <ul>
        <li>800 გ კარტოფილი</li>
        <li>120 მლ რძე</li>
        <li>40 გ კარაქი</li>
        <li>მარილი გემოვნებით</li>
      </ul>
    </section>
    <section>
      <h2>მომზადება</h2>
      <ol>
        <li>გათალეთ კარტოფილი, დაჭერით თანაბარ ნაჭრებად და დაფარეთ ცივი წყლით.</li>
        <li>დაამატეთ მარილი და მოხარშეთ, სანამ ჩანგალი კარტოფილში ადვილად შევა.</li>
        <li>გადაწურეთ წყალი და ცხელი კარტოფილი კარაქთან ერთად დასრისეთ.</li>
        <li>თანდათან შეურიეთ თბილი რძე და პიურე ცხლად მიირთვით.</li>
      </ol>
    </section>
    <section>
      <h2>წყარო</h2>
      <a href="https://en.wikipedia.org/wiki/Mashed_potato" target="_blank" rel="noopener noreferrer">კარტოფილის პიურე — ვიკიპედია</a>
    </section>
  </main>
  <footer>&copy; 2026 ქართული სამზარეულო</footer>
</body>
</html>
"""

CSS = """* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; background: #faf4e8; margin: 0; }
header { background: #573722; color: white; padding: 20px 40px; }
.meta { color: #f6e4cb; }
main { padding: 20px 40px; }
.card {
  background: white;
  padding: 20px;
  border: 1px solid #ded3c5;
  border-radius: 10px;
  margin-bottom: 20px;
}
h2 { color: #573722; }
li + li { margin-top: 6px; }
footer { text-align: center; color: #666; padding: 12px; }
"""


def main():
    root = Path(__file__).resolve().parent
    plain = root / "ex1_recipe"
    styled = root / "ex3_recipe_css"
    plain.mkdir(exist_ok=True)
    styled.mkdir(exist_ok=True)
    (plain / "index.html").write_text(HTML, encoding="utf-8")
    page = HTML.replace("</head>", '  <link rel="stylesheet" href="style.css">\n</head>')
    page = page.replace("<section>", '<section class="card">')
    page = page.replace("<p>", '<p class="meta">')
    (styled / "index.html").write_text(page, encoding="utf-8")
    (styled / "style.css").write_text(CSS, encoding="utf-8")


if __name__ == "__main__":
    main()
