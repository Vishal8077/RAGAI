import arxiv

client = arxiv.Client()
search = arxiv.Search(
    query="large language models",
    max_results=5,
    sort_by=arxiv.SortCriterion.Relevance
)

for i, result in enumerate(client.results(search)):
    print(f"Document {i+1}:")
    print("Title:", result.title)
    print("Authors:", [a.name for a in result.authors])
    print("Summary:", result.summary[:500])
    print()