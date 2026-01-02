from langgraph.graph import StateGraph, START, END
from states import *
from db.Connect import connect
from Crawler.Crawler import init_crawler
############################
##        SET UP          ##
############################

connect()


class Nodes:
    ResumeParser = "ResumeParser"
    MetadataLoader = "MetadataLoader"
    JobManager = "JobManager"
    LoginManager = "LoginManager"
    # CallAI = "Call_AI"
    LoginFormFind="LoginFormFind"
    LoginFormFill="LoginFormFill"
    LoginFormCheck="LoginFormCheck"
############################
##      GRAPH NODES       ##
############################

graph = StateGraph(AgentState)
graph.add_node(Nodes.ResumeParser , States.parseResume)
graph.add_node(Nodes.MetadataLoader, States.metadataLoader)
graph.add_node(Nodes.JobManager,States.jobManager)
graph.add_node(Nodes.LoginManager, States.loginManager)
graph.add_node(Nodes.LoginFormFind, States.loginFormFind)
graph.add_node(Nodes.LoginFormFill,States.loginFormFill)
graph.add_node(Nodes.LoginFormCheck,States.loginFormCheck)
# graph.add_node(Nodes.CallAI, States.CallAI)
############################
##      GRAPH EDGES       ##
############################

graph.add_edge(START,Nodes.ResumeParser)
graph.add_edge(Nodes.ResumeParser, Nodes.MetadataLoader)
graph.add_edge(Nodes.MetadataLoader,Nodes.JobManager)
graph.add_edge(Nodes.JobManager,Nodes.LoginManager)
graph.add_edge(Nodes.LoginManager,Nodes.LoginFormFind)
graph.add_edge(Nodes.LoginFormFind,Nodes.LoginFormFill)
graph.add_edge(Nodes.LoginFormFill,Nodes.LoginFormCheck)

graph.add_conditional_edges(Nodes.LoginManager,
                            lambda x : UserInfo.isLoggedIn,
                            {
                                True:Nodes.JobManager,
                                False:END
                             })
# graph.add_conditional_edges(
#     Nodes.JobManager,
#     lambda state: state['next_node'],  # Provide default empty string if next_node is None
#     {
#         "Loop": Nodes.JobManager,
#         # Nodes.CallAI:Nodes.CallAI,
#         Nodes.LoginManager:Nodes.LoginManager,
#         "End":END
#     }
# )
# graph.add_conditional_edges(
#     Nodes.LoginManager,
#     lambda state: state['next_node'],  # Provide default empty string if next_node is None
#     {
#         "Loop": Nodes.JobManager,
#         # Nodes.CallAI:Nodes.CallAI,
#         "End":END
#     }
# )
# graph.add_conditional_edges(
#     Nodes.CallAI,
#     lambda state: state['prev_node'] if state['iterator'] > 0 else "End",  # Return prev_node if iterator > 0, otherwise End
#     {
#         "Loop": Nodes.JobManager,
#         Nodes.JobManager:Nodes.JobManager,
#         Nodes.LoginManager:Nodes.LoginManager,
#         "End":END
#     }
# )
############################
##      GRAPH COMPILE     ##
############################

app = graph.compile()

# Initial state with all required fields
initial_state = {
    "prompt": "",
    "output": "",
    "iterator": 0,
    "next_node":"End",
    "prev_node":"START"
}

async def main():
    # Run the application with initial state
    await init_crawler()
    await app.ainvoke(initial_state)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())