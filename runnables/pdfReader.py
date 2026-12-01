
from langchain_community.document_loaders import TextLoader
from langchain_anthropic import ChatAnthropic
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Load documents
loader = TextLoader("docs.txt", encoding="utf-8")
documents = loader.load()

# 2. Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = text_splitter.split_documents(documents)

# 3. Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 4. Create FAISS vector store
vectorStore = FAISS.from_documents(
    documents=docs,
    embedding=embeddings
)

# 5. Create retriever
retriever = vectorStore.as_retriever(
    search_kwargs={"k": 4}
)

# 6. Define query
query = "What are the key takeaways from the documents?"

# 7. Retrieve relevant documents
retrieved_docs = retriever.invoke(query)

# 8. Combine retrieved text
retrieved_text = "\n\n".join(
    [doc.page_content for doc in retrieved_docs]
)

# 9. Initialize Claude model
model = ChatAnthropic(
    model="claude-3-5-sonnet-latest",
    temperature=0.7
)

# 10. Create prompt
prompt = f"""
Based on the following context, answer the question.

Question: {query}

Context:
{retrieved_text}

Provide a clear and concise answer using only the information
available in the context.
"""

# 11. Generate answer
answer = model.invoke(prompt)

# 12. Print result
print("\nGenerated Report:\n")
print(answer.content)
