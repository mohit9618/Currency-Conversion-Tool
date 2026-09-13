
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import requests
from langchain_core.tools import InjectedToolArg
from typing import Annotated
import json
from dotenv import load_dotenv
load_dotenv()


# tool create

@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
  """
  This function fetches the currency conversion factor between a given base currency and a target currency
  """
  url = f'https://v6.exchangerate-api.com/v6/5d08970b5e08cb1ec20908b5/pair/{base_currency}/{target_currency}'

  response = requests.get(url)
  data = response.json()

  return data["conversion_rate"]

@tool
def convert(base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
  """
  given a currency conversion rate this function calculates the target currency value from a given base currency value
  """

  return base_currency_value * conversion_rate


# tool binding
llm = ChatGoogleGenerativeAI(model = 'gemini-3.7-flash')
llm_with_tools = llm.bind_tools([get_conversion_factor,convert])


# tool calling
messages = [HumanMessage("Use the available tools to find the current USD to INR conversion factor, then convert 10 USD to INR.")]
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)


for tool_call in ai_message.tool_calls:
  # execute the 1st tool and get the value of conversion rate
  if tool_call['name'] == 'get_conversion_factor':
    tool_message1 = get_conversion_factor.invoke(tool_call)
    # fetch this conversion rate
    conversion_rate = float(tool_message1.content)
    # append this tool message to messages list
    messages.append(tool_message1)


ai_message2 = llm_with_tools.invoke(messages)
messages.append(ai_message2)

# execute the 2nd tool using the conversion rate from tool 1
for tool_call in ai_message2.tool_calls:
  if tool_call['name'] == 'convert':
    base_val = tool_call["args"]["base_currency_value"]
    result = base_val * conversion_rate
    # fetch the current arg
    tool_message2 = convert.invoke({
        "base_currency_value": base_val,
        "conversion_rate": conversion_rate
    })
    messages.append(tool_message2)



final_response = llm_with_tools.invoke(messages)
print(final_response.content)
