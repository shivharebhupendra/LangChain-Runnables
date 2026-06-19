from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = HuggingFaceEndpoint(repo_id='meta-llama/Llama-3.1-8B-Instruct', task='text-generation')

model = ChatHuggingFace(llm=llm)

prompt1 = PromptTemplate(
    template='Write an one line short explanation about the {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Write an explanation of the given line {text}',
    input_variables=['text']
)

one_line_exp = RunnableSequence(prompt1,model,parser)

parallel_chain = RunnableParallel(
    {
        'shor_exp': RunnablePassthrough(),
        'full_exp': RunnableSequence(prompt2,model,parser)
    }
)

final_chain = RunnableSequence(one_line_exp,parallel_chain)

result = final_chain.invoke({'topic':'AI'})

print(result)
