from format_newspaper_page import formatNewspaperPage

def test1():
    assert formatNewspaperPage([["The","quick","brown","fox"],["jumps","over","it"]], ["LEFT","RIGHT"], 10) == ["The quick ","brown fox ","jumps over","        it"]

def test2():
    assert formatNewspaperPage([["a","bb","ccc","d"]], ["RIGHT"], 4) == ["a bb"," ccc","   d"]

def test3():
    assert formatNewspaperPage([["one","two"],["one","two"]], ["LEFT","RIGHT"], 8) == ["one two "," one two"]

def test4():
    assert formatNewspaperPage([["12345","x"]], ["LEFT"], 5) == ["12345","x    "]