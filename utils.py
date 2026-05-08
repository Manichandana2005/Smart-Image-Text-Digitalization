def save_text(text):
    with open("output/result.txt", "w", encoding="utf-8") as f:
        f.write(text)