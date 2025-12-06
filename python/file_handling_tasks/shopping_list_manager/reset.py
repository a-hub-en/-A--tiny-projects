original_content = ("""milk
bread
eggs""")

def reset_file(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(original_content)

reset_file("shoplist.txt")