from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic:str)->dict:
    #search agent is working
    print("\n"+"="*30)
    print("Step 1: Search agent is Working...")
    print("="*30)

    state ={}
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
                        "messages": [(
                            "user",
                            f"Find recent, reliable, and detailed information about: {topic}\n\n"
                            "After calling the web_search tool, return the results strictly in"
                            " this format:\n"
                            "Title:\n"
                            "URL:\n"
                            "Snippet:",
                        )]
                    })
    state["search_results"] = search_result['messages'][-1].content

    print("\n search result ",state['search_results'])



    print("\n"+"="*30)
    print("Step 2 : Scrape agent is Working...")
    print("="*30)

    scraped_agent = build_reader_agent()
    scraped_result = scraped_agent.invoke({
                        'messages':[('user',
                                      f'Based on search result about tpoic {topic}'
                                      f"Pick the most relavent URL and scrape it for deeper content\n\n."
                                      f"Search Results:\n{state['search_results']}"
                                    )]
                        })
    state['scraped_content'] = scraped_result['messages'][-1].content
    print("\n Scraped result:", state['scraped_content'])

    
    #step 3 - writer chain 

    print("\n"+" ="*30)
    print("step 3 - Writer is drafting the report ...")
    print("="*30)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })

    print("\n Final Report\n",state['report'])


    #critic report 

    print("\n"+" ="*30)
    print("step 4 - critic is reviewing the report ")
    print("="*30)

    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state


