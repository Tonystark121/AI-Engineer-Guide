Langchain, LamaIndex, Haystack -> offer similar capability

what is Langchain?
    a open source framework to create applications powered with LLM. It helps/handles in orcehstration, branching, decision, failures, retrival with LLM when created

LangChain: Helps you build the components and interactions of an LLM application.
LangGraph: Helps you control how those components execute as a stateful workflow or agent.

what we can build?
    conversational chatbots
    AI Knowledge Assistant
    AI Agents
    Workflow Automation
    Summarization/Research Assistant


components of LangChain:    
    Model
    Prompts
    Chains
    Memory
    Indexs
    Agents


####### Models. ##########

In LangChain "models" are the core interfaces through which you interact with ai models. 
    when we develop a chatbots -> there are two major problem arises with it : first that model able to understand the context of problem. second: It should give correct result based on the same problem. With intro to LLM this problem solved. Now let say company want to integrate a bot then putting whole LLM to their server will be a insane problem for API integration introduced. Now with API another problem arises that different model have different way/syntax of calling which will again cause problem if we want to switch from one model to another. This problem again solved by LangChain as it act as interfaces black box just need a small change to change the model

    The Model component in LangChain is a crucial part of the framework, design to falicitate interaction with various language models and models 

    It abstract the complexicity of working directly with different LLMs, chat models, & embedding models provinding a uniform interface to communicate with them. This makes it easier to build applications that rely on AI generated text, text embeddings for similarity search and retrieval augmented generation


    It is of two types: Language Model, Embedding Models

    Language Models : text input -> text output
    LLMs : General purpose models that is used for generating text, summary, codes. They take a (or plain text) as input and returns a string. They are traditionally older models and are not used much now.
    chat models : Language models that are specialized for conversational tasks. They take a sequence of messages as inputs and return chat message inputs and return chat messages as output (as opposed to using plain text). these are traditionally newer models and used mode in comparision to the LLM

    Feature: 
        Purpose -> LLM: Free form text generation  Chat models: optimzed for multi turn conversation
        Training Data -> LLM: General text corpora(book & articles)  Chat models: Fine tuned on chat datasets (dialogue, user assitant conversation)
        Memory & Context -> LLM: No built in memory  Chat models: Supports structured conversation history
        Role & Awareness -> LLM: No understanding of user & assistant roles  Chat models: understand "system", "user", & "assistant" roles
        Example Models -> LLM: GPT-3, Llama 2 - 7B, OPT-1.3B  Chat models: GPT-4, GPT - 3.5-turbo, Llama-2-chat, Mistral-instruct, claude
        Use cases -> LLM: Text Generation, Summarization, translation, creative writing, code generation.  Chat models: conversational AI, chatbots, virtual assistants, customer support, AI tutors


    Temperature: It is a parameter which control the randomness of a language model's output. It affect how creative or deterministic the response are.'
        Lower values(0.0-0.5): More deterministic & predictable
        Higher values(0.7 - 1.5): More random, creative & diverse

    Usercase: Factual answer -> 0.0 - 0.3
    Balanced response -> 0.5 - 0.7
    creative writing, storytelling, jokes -> 0.9 - 1.2
    Maximum randomness (wild ideas & randomness) -> 1.5+

    max_complete_tokens: 

Open Source Models: freely available AI models that can be downloaded, modified, fine-tuned, and deployed without restriction from a central provider. unlike closed source model such as OpenAI, etc they allowfull control & customization

######### Prompts.   ############
with LangChain we can add following types of prompts to increase user experience with chatbots
1. Dynamic & Resuseable Prompts 2. Role based Prompts  3. Few Shots Prompts

It is a structure way to create prompt templates dynamically by inserting varaibles into a predefined templates. Instead of hardcoding prompts, Prompts templates allow you to define placeholder that can be filled in at runtime with different inputs

This make it dynamic, resuseable, flexibale, easy to manage, especially when working with dynamic user inputs or automated workflows


Why use prompt templates over fString?

1. Default Validation
2. Resuseable
3. LangChain Ecosystem

Models (Invoke) : Single Messages (Single turn or stand alone messages)
                       1.  Static.       2. Dynamic (PromptTemplates)

                  List of Messages(Multi Turn Conversation)
                       1. Static Messages (System Message, Human Message, AI Message)
                       2. Dynamic (ChatPromptTemplates)


Message placeholder:
    dynamically add input in a prompt template.


######### CHAINS.   ###########

it is a concept to create pipeline such that output of previous response is auto passed to next chain



######## Structured Outputs. ##############

structure output refers to output from LLM in a well defined data format (json, xml, etc) rather than text. This make model data easier to parse and work programmatically.

Uses: Data Extraction, API Buildinds, Agents.

to define proper schema for response type, we generally use TypeDict which clearly state the format in which answer should be generated. But the only issue is its not validate the schema means if due to ballunation LLM generate wrong response it can accept it as well. 

To overcome this issue, we use pydantic: It is a data validation and data parsing library for python. it ensure data is structured, type-safe, 

using with_structured_output provide two method:  json method (which deal output in json structure prefered my model Claude, gemini) another is function calling (which return data in function call prefered by OPENAI agents)


Output Parser -> it help to convert raw LLM response into structured format like JSON, CSV, pydantic model, more. They ensure consistency, validation, and ease use in application

types: 
    StrOutputParser -> 


###### Indexes   ##########

indexes connect your application to external Knowledge - such as pdf, website or db. it consist of Doc loader, text splitter, vector storage, Retrievers


######## Memory #######

LLM API calls are stateless. the memory feature in langchain help to solve this problem.
    eg: Conversation buffer memory, Conversation buffer window memory, Summarization based memory, Custom memory


######## Agents  #########

chatbots with reasoning and decision capibility and having access to external tools are termed as agents.





###### When creating a PDF Loader 
Here are the components Involve: First Upload Document -> Split Document -> Generate Embedding -> Store In DB -> Retrieval -> LLM -> Parser
LLM is a very smaller part of the whole process.

Now whenever we are creating AI application there are some which will always be used:

1. Prompt creation & giving input to LLM
2. while text reader everytime doing retrieval and generating attaching with query. so they analayse the scenario and created chains for every such scenario


Runnable -> There are two types of runnables [Task Specific, Primitive Runnables]