from db.Connect import getWebsiteMetaData
from config import *
from typing import TypedDict, List, Dict, Any
from Resume_Parser.Pdf_parser import extract_links_from_pdf_file,parse_pdf_from_file,download_pdf_from_url
import google.generativeai as genai
from google.generativeai import types
from prompt import *
from tools import TOOLS,function_toolcall
from utils import *
from UserInfo import UserInfo
############################
##      CONFIGURATION     ##
############################

genai.configure(api_key=config.GEMINI_API_KEY)

gemini_model = genai.GenerativeModel(config.GEMINI_MODEL)

############################
##        VARIABLES       ##
############################

resume_parsed: bool = False

class AgentState(TypedDict): 
    prompt: str
    output: any
    iterator:int
    prev_node:str
    next_node:str

async def CallAI(prompt, selected_tools =[]) -> str :
        print("AI CALLED ✅")
        Tools = []
        if selected_tools and selected_tools[0]:
            Tools = [types.Tool(function_declarations=selected_tools)]
        try:
            response = gemini_model.generate_content(
                prompt,
                tools=Tools
            )
            
            res = response.candidates[0].content.parts[0]
          
            if res.function_call and len(res.function_call.args) > 0:
                print("tool_call : ", res.function_call.name)
                result = await function_toolcall(res.function_call.name, res.function_call.args)
                UserInfo.call_history += f"{res.function_call.name} executed : {result} \n"
                return result
            else:
                result ="AI response : "+ res.text
                UserInfo.call_history += result + '\n'
                return result
        except Exception as e:
            print(f"Error calling AI: {str(e)}")
            return "Error occurred while generating response"
############################
##      AGENT STATES      ##
############################

class States:
    def parseResume(state: AgentState) -> AgentState:
        print("----------PARSING RESUME------------")
        if(resume_parsed):
            print("Resume Already Parsed ⚠️")
        else:
            resume_name = download_pdf_from_url(config.RESUME_URL)
            UserInfo.resume_path = config.DownloadPathPDF+resume_name
            UserInfo.resume_text = parse_pdf_from_file(UserInfo.resume_path)
            UserInfo.resume_links = extract_links_from_pdf_file(UserInfo.resume_path)
            print("Resume Parsed ✔️ ")
        return state

    def metadataLoader(state: AgentState) -> AgentState:
        print("----------GETTING METADATA OF SITE----------")
        UserInfo.metadata = getWebsiteMetaData(config.COMPANY_NAME)
        print("Loaded Metadata ✔️ ")
        return state

    def jobManager(state: AgentState) -> AgentState:
        print("------✨JOB MANAGER ✨-------")
        return state

    def loginManager(state: AgentState) -> AgentState:
        print("######### LOGIN MANAGER ##########")
        state['iterator'] = 10
        return state
    
    async def loginFormFind(state: AgentState) ->AgentState:
        print("######### LOGIN FORM FIND ##########")
        while(state["iterator"] >0):
            response = await CallAI(Prompt.login_manager()+UserInfo.call_history ,[TOOLS.find_elements,TOOLS.goto_url,TOOLS.click_element])
            print("Respone: "+response)
            j = extract_json(response)
            if 'success' in j:
                print("J is ",j)
                state['output'] = j
                UserInfo.call_history = "";
                return state
            print(UserInfo.call_history)
            state['iterator'] -=1
        
    async def loginFormFill(state: AgentState) ->AgentState:
        print("######### LOGIN FORM FILL ##########")
        while(state['iterator'] > 0):
            print(state['output'])
            response = await CallAI(Prompt.form_fill_manager(state['output']['selector']) + UserInfo.call_history, [TOOLS.click_element , TOOLS.fill_input ,TOOLS.find_elements])
            print(UserInfo.call_history)
            state['iterator'] -=1;

        
    
    def loginFormCheck(state: AgentState) ->AgentState:
        print("######### LOGIN FORM CHECK ##########")