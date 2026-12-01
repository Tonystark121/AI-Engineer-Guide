from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker
from langchain.embeddings import Embeddings
from langchain_community.document_loaders import TextLoader

loader = TextLoader('doc.txt')
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 250, 
    chunk_overlap = 0
)
# split_text for text as strin
# for document use -> split_Document
# to use for special documents like code, markdown use: RecursiveCharacterTextSplitter.from_language( language = Language.python, chunk_size = 200, chunk_overlap = 0)

# result = splitter.split_text(docs[0].page_content)
result = splitter.split_documents(docs)

text_splitter = SemanticChunker(
    Embeddings(), breakpoint_threshold_type='standard_deviation',
    breakpoint_threshold_amount=1
)

print(len(result))

for res in result:
    print (res, sep='\n')
