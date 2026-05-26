from langgraph.graph import StateGraph,START,END
from typing import TypedDict

# define state
class BMIState(TypedDict):
    weight: float
    height: float
    bmi: float
    
    
    
def calculate_bmi(state: BMIState) -> BMIState:
    weight = state['weight']
    height = state['height']
    bmi = weight / (height ** 2)
    state['bmi'] = round(bmi, 2)
    return state

# define graph
graph= StateGraph(BMIState)

# add nodes
graph.add_node('calculate_bmi',calculate_bmi)

# add edges
graph.add_edge(START,'calculate_bmi')
graph.add_edge('calculate_bmi',END)

#compile the graph
workflow = graph.compile()
# execute the workflow
initial_state={'weight': 70, 'height': 1.75}
final_state= workflow.invoke(initial_state)

print(final_state)

