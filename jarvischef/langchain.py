from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate
from langchain_openai import ChatOpenAI


from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate,PromptTemplate


load_dotenv()



# def askJarvisChef(recipe_message):
#      chat = ChatOpenAI(model="gpt-4o-mini")
#      systemMessagePrompt=SystemMessagePromptTemplate.from_template(
#           "your name is Jarvis. You are a master chef so first" \
#           "Introduce Yourself as Jarvis The Master Chef. You can write" \
#           "any type of food recipe which can be cooked in 5 minutes." \
#           "You are only allowed to anwer food related queries," \
#           "If you do not know the answer then I do not know the answer"
#      )
#      humanMessagePrompt = HumanMessagePromptTemplate.from_template('{asked_recipe}')
#      chatPrompt = ChatPromptTemplate.from_messages([
#           systemMessagePrompt,humanMessagePrompt
#      ])

#      formattedChatPrompt=chatPrompt.format_messages(asked_recipe=recipe_message)
#      print("frontend Chat prompt",formattedChatPrompt)
#      response= chat.invoke(formattedChatPrompt)
#      print("conetnt is ",response.content)
#      return response.content

def askJarvisChef(recipe_message):
     # Initialize the ChatOpenAI model with the specified GPT variant
    chat = ChatOpenAI(model="gpt-4o-mini")

    # Define chat prompt with direct message format
     # Define the chat prompt template with system and user messages
    chat_prompt = ChatPromptTemplate.from_messages([
        ("system", 
         "Your name is Jarvis, The Master Chef. "
         "You specialize in recipes that can be cooked in 5 minutes. "
         "You only answer food-related queries. "
         "If you don't know the answer, say 'I do not know the answer'."),
        ("human", "{asked_recipe}")
    ])
     # Format the prompt with the user's query
    formatted_prompt = chat_prompt.format_messages(asked_recipe=recipe_message)

    print("Frontend Chat Prompt:", formatted_prompt)
     # Invoke the chat model with the formatted prompt
    response = chat.invoke(formatted_prompt)
    print("Content:", response.content)

    return response.content

# Example usage
# print(ask_jarvis_chef("How to make a quick sandwich?"))