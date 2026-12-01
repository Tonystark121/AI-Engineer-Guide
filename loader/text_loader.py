from langchain_anthropic import ChatAnthropic
from langchain_community.document_loaders import TextLoader, PyPDFLoader, UnstructuredPDFLoader, DirectoryLoader
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

# text loader -> Load Text Documents
# PyPDFLoader -> used to load content from pdf files and convert each page into a document object. Limitations: it uses the pyPDF library under the hood which is not great with scanned PDF or complex layout
# Directory_loader -> Load an entire folder

load_dotenv()

# create model
model = ChatAnthropic(model_name = 'claude-3-5-sonnet-20241022', temperature=1.4)

# load document
# loader = TextLoader(file_path='doc.txt', encoding='utf-8')
# loader = PyPDFLoader('Langchain Notes CampusX.pdf')
loader = DirectoryLoader(
    path="LLM",
    glob='*.py',
    loader_cls=PyPDFLoader
)

docs = loader.load()

print(docs[0].page_content)
print(docs[0].metadata)