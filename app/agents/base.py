import logging
logger = logging.getLogger(__name__)

def ask(agent, question : str, conversation_id: str) -> str:
    response= agent.invoke({"messages": [{"role": "user", "content": question}]},
                           config ={
                               "configurable": {
                                   "thread_id": conversation_id
                               }
                           })
    for message in response["messages"]:
        if message.type=="tool":
            logger.info("used tool: %s - %s", message.name, message.content)
    return response["messages"][-1].content