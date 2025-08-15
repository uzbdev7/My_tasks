def ends_with_gram(words: list[str]) -> list[str]:
   lst = [i for i in words if "gram" == i[-4::]]
   return lst
words = ["telegram", "Instagram", "hello", "program", "diagram", "world"]
print(ends_with_gram(words))
