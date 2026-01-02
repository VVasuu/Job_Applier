from google.generativeai import types
from Crawler.Crawler import crawler
from UserInfo import UserInfo

class TOOLS:
    fill_input = {
        "name":"fill_input",
        "description":"""It can fill values in a single input field of different types by using playwright selector and a value""",
        "parameters":{
            "type":"object",
            "properties":{
                "selector":{
                    "type":"string",
                    "description":"A selector of input"
                },
                "value":{
                    "type":"string",
                    "description":"Value that will be filled in input"
                }
            },
            "required":["selector","value"]
        }

    }
    click_element = {
        "name":"click_element",
        "description":"""It can click on elements on a page by using playwright selector""",
        "parameters":{
            "type":"object",
            "properties":{
                "selector":{
                    "type":"string",
                    "description":"A selector of element that will be clicked"
                },
            },
            "required":["selector"]
        }

    }
    find_elements = {
            "name": "find_elements",
            "description": """It can find multiple HTML elements in a given array like ["a" , ".job_link" , "#job-post"] and will return a string containing all the element in the page. String Argument passed should be compatible with queryselectorAll""",
            "parameters": {
                "type": "object",
                "properties": {
                    "selectors": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        },
                        "description": "List of CSS selectors to find elements on the page"
                    }
                },
                "required": ["selectors"]
            }
    }
    goto_url = {
            "name": "goto_url",
            "description": "Navigates to the page",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "Link of the page to navigate"
                    }
                },
                "required": ["url"]
            }
    }


async def function_toolcall(name,args):
 
    result = ""
    if(name == "find_elements"):
        result = f"Elements Found : '{await crawler.find_elements(args['selectors'])}'"
    elif(name == 'click_element'):
        result = f"Element Clicked : '{await crawler.click_element(args['selector'])}'"
    elif(name == 'fill_input'):
        result = f"Input {args['selector']} Filled  Value : '{await crawler.fill_input(args['selector'],args['value'])}'"
    elif(name == 'goto_url'):
        result = f"Navigated to {await crawler.goto(args['url'])}"
    
    UserInfo.current_url = await crawler.get_current_url()
    return result


        
