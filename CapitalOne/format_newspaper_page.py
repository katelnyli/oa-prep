# https://www.fastprep.io/problems/capital-one-format-newspaper-page
from typing import List

def formatNewspaperPage(paragraphs: List[List[str]], aligns: List[str], width: int) -> List[str]:
    def pack(paragraph, width):
        res = []
        fit = width
        line = ""
        for word in paragraph:
            length = len(word)
            if line == "":
                fit -= length
                line += word
            elif length < fit:
                fit -= (length + 1)
                line += " " + word
            else:
                res.append(line)
                line = word
                fit = width - length

        res.append(line)
        return res

    res = []
    for i, p in enumerate(paragraphs):
        lines = pack(p, width)
        align = aligns[i] == "LEFT"


        for line in lines:
            length = len(line)
            spaces = " " * (width - length)

            if align:
                res.append(line + spaces)
            else:
                res.append(spaces + line)

    return res

        

