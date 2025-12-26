from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from find_celebrity import get_celebrity_persona
import os
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint


# model 
_ = HuggingFaceEndpoint(
    model =  "deepseek-ai/DeepSeek-V3.2", 
    task = "text_generation", 
    temperature= 0.2
)
model =ChatHuggingFace(llm = _)


class FanZone:
    def __init__(self):
        # Initialize empty chat history
        self.chat_history = []
        self.current_celebrity = None
        
    def main(self):
        print("FanZone! Chat with your favorite celebrities!")
        print("Type 'exit' to end the chat or 'new celebrity' to switch characters \n")
        
        while True:
            # Get celebrity name if not set
            if not self.current_celebrity:
                celebrity_input = input("Which celebrity would you like to chat with? (e.g., Elon Musk, Shah Rukh Khan, etc.): ")
                
                if celebrity_input.lower() == 'exit':
                    print("Thanks for using FanZone!\n chat end.")
                    break
                
                self.current_celebrity = celebrity_input.strip()
                
                # Create system message with celebrity persona
                system_content = get_celebrity_persona(self.current_celebrity)
                system_message = SystemMessage(content=system_content)
                
                # Initialize chat history with system message
                self.chat_history = [system_message]
                
                print(f"\nNow chatting with {self.current_celebrity}! ")
                print(f"{self.current_celebrity}: Hello! How can I connect with you today?\n")
                
                # Add initial AI greeting
                greeting = f"Hello! I'm {self.current_celebrity}. How can I connect with you today?"
                self.chat_history.append(AIMessage(content=greeting))
            
            # Get user input
            user_input = input(f"You (to {self.current_celebrity}): ")
            
            if user_input.lower() == 'exit':
                print(f"\nThanks for chatting with {self.current_celebrity}!")
                break
            
            if user_input.lower() == 'new celebrity':
                print("\nSwitching to a new celebrity...\n")
                self.current_celebrity = None
                continue
            
            # Add user message to history
            self.chat_history.append(HumanMessage(content=user_input))
            
            try:
                # Get response from LLM with entire chat history
                response = model.invoke(self.chat_history)
                
                # Extract the content
                ai_response = response.content
                
                # Add AI response to history
                self.chat_history.append(AIMessage(content=ai_response))
                
                print(f"\n{self.current_celebrity}: {ai_response}\n")
                
            except Exception as e:
                print(f"Error: {e}")
                print("Please check your API key and internet connection.")
                break
        



