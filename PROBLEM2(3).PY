letter = '''dear <|NAME|>,
                 you are selected!
                 <|date|>'''

print(letter.replace ("<|NAME|>", "priya").replace( "<|date|>","23 april"))
