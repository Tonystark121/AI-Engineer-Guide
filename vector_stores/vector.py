# vector stores -> it a system designed to store & retrieve data represented as numerical vectors.
# Key features -> Storage : ensures that the vector & their associated metadata are retained, whether in memory or lookups or up-disk or durability & large scale use.
            # Similarty Search -> Helps retrieve the vectors & most similar to a query vector. 
# Indexing -> Provides a data structure or method that enables fast similar searches on high dimensional vectors.
# CRUD operation -> Manage the lifecycle of data -> adding new vectors, reading them, updating existing entries, removing outdated vectors.

# Use cases: 
    # 1. Semantic Search
    # 2. RAG
    # 3. Recommended System
    # 4. Image/Multimedia Search



from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

# Initialize embedding model
embedding_function = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create documents
doc1 = Document(
    page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history. Known for his aggressive batting style and fitness, he has led the Royal Challengers Bangalore in multiple seasons.",
    metadata={"team": "Royal Challengers Bangalore"}
)

doc2 = Document(
    page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles. He's known for his calm demeanor and ability to play big innings under pressure.",
    metadata={"team": "Mumbai Indians"}
)

doc3 = Document(
    page_content="MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings to multiple IPL titles. His finishing skills, wicketkeeping, and leadership are legendary.",
    metadata={"team": "Chennai Super Kings"}
)

doc4 = Document(
    page_content="Jasprit Bumrah is considered one of the best fast bowlers in T20 cricket. Playing for Mumbai Indians, he is known for his yorkers and death-over expertise.",
    metadata={"team": "Mumbai Indians"}
)

doc5 = Document(
    page_content="Ravindra Jadeja is a dynamic all-rounder who contributes with both bat and ball. Representing Chennai Super Kings, his quick fielding and match-winning performances make him a key player.",
    metadata={"team": "Chennai Super Kings"}
)

docs = [doc1, doc2, doc3, doc4, doc5]

# Create vector store instance
vector_store = Chroma(
    embedding_function=embedding_function,
    persist_directory="./my_chroma_db",
    collection_name="sample"
)

# Add documents
vector_store.add_documents(docs)

# Retrieve stored data
print("\n--- Stored Documents ---")

print(
    vector_store.get(
        include=["embeddings", "documents", "metadatas"]
    )
)

# Similarity search
print("\n--- Similarity Search ---")

res1 = vector_store.similarity_search(
    query="Who among these are a bowler?",
    k=2
)

for doc in res1:
    print(doc.page_content)
    print(doc.metadata)

# Similarity search with scores
print("\n--- Similarity Search With Score ---")

res2 = vector_store.similarity_search_with_score(
    query="Who among these are a bowler?",
    k=2
)

for doc, score in res2:
    print("Document:", doc.page_content)
    print("Score:", score)

# Metadata filtering
print("\n--- Metadata Filtering ---")

res3 = vector_store.similarity_search(
    query="Who are the players?",
    k=5,
    filter={"team": "Chennai Super Kings"}
)

for doc in res3:
    print(doc.page_content)
    print(doc.metadata)


# update documents
updated_doc1 = Document(
    page_content="Virat Kohli, the former captain of Royal Challengers Bangalore (RCB), is renowned for his aggressive leadership and consistent batting performances. He holds the record for the most runs in IPL history, including multiple centuries in a single season. Despite RCB not winning an IPL title under his captaincy, Kohli's passion and fitness set a benchmark for the league. His ability to chase targets and anchor innings has made him one of the most dependable players in T20 cricket.",
    metadata={"team": "Royal Challengers Bangalore"}
)

vector_store.update_document(document_id='f02a0afb-40a4-4336-a5cd-90cadce84c7a', document=updated_doc1)

# view documents
print(vector_store.get(include=['embeddings','documents', 'metadatas']))