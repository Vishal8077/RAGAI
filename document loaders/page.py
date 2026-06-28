from langchain_community.document_loaders import WebBaseLoader

url = "https://www.geeksforgeeks.org/python-programming-language/"
loader = WebBaseLoader(url)
data = loader.load()

print(data)