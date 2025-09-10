import os
import openai

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']

template_string = """Translate the text \
that is delimited by triple backticks \
into a style that is {style} .\
test: ```{test}```
"""

from langchain.chat_models import ChatOpenAI

prompt_template = ChatPromptTemplate.from_template(template_string)