from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import TokenTextSplitter

data = PyPDFLoader("document loaders/GRU.pdf")
doc = data.load()

splitter = TokenTextSplitter(chunk_size=1000, chunk_overlap=0)

chunks = splitter.split_documents(doc)


print(chunks[0].page_content)