import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# Use the standard public path
from langchain_community.output_parsers import StructuredOutputParser, ResponseSchema

load_dotenv()

# Gemini 2.0 Flash is the 2026 stable standard
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

schema = [
    ResponseSchema(name='fact_1', description='Fact 1 about the topic'),
    ResponseSchema(name='fact_2', description='Fact 2 about the topic'),
    ResponseSchema(name='fact_3', description='Fact 3 about the topic'),
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template='Give 3 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

chain = template | model | parser

# Execute
result = chain.invoke({'topic': 'black hole'})

print(result)




# So, this is the actual code of structured output parser. As you can see, we are defining a schema for the output that we want from the model. The model will then generate a response that adheres to this schema, and the parser will extract the information accordingly. 

# This way, we can enforce a specific structure on the model's response and ensure that we get the desired information in a consistent format.



# Now, the probelm of structured output parser is that it doesn't work for "data-validation". So, if the model's response is not in the expected format, we will get an error. This is where pydantic output parser comes into play.