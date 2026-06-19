from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# basic example
# def word_counter(text):
#     return len(text.split())

# runnable_word_counter = RunnableLambda(word_counter)
# print(runnable_word_counter.invoke('Hi, How are you?'))

llm = HuggingFaceEndpoint(repo_id='meta-llama/Llama-3.1-8B-Instruct', task='text-generation')

model = ChatHuggingFace(llm=llm)

prompt = PromptTemplate(
    template='Write an one line short explanation about the {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()



one_line_exp = RunnableSequence(prompt,model,parser)

parallel_chain = RunnableParallel(
    {
        'shor_exp': RunnablePassthrough(),
        'word_count': RunnableLambda(lambda x: len(x.split()))
    }
)

final_chain = RunnableSequence(one_line_exp,parallel_chain)

result = final_chain.invoke({'topic':'AI'})

print(result)
