from langchain_community.document_loaders import TextLoader

data = TextLoader("document loaders/notes.txt")
# data = loader.load()

print(data)