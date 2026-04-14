from src.tools.text.cleaner import clean_txt

def test_clean_text():
    text = "hello!!!\n\nWorld@@@\n"
    result = clean_txt(text)

    print("结果: ")
    print(result)