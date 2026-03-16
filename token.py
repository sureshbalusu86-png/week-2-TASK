from transformer import AutoTokenizer
text="What is gen ai?"
a=AutoTokenizer.from_pretrained("bert_based_uncased")
b=a.tokenize(text)
c=a.convert_tokens_to_ids(b)
print(a)
print(b)
print(c)
