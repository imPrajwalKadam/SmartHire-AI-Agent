"""
===========================================================================
SmartHire AI Agent
 
===========================================================================
Author : Prajwal Predeep Kadam
Date : 28/12/2026

Description :
This Project  is text - based AI Mock Interview Agent

this project demonstrates  the prectical implimentation of :
 
1. Ai agent 
2. LLM Integration 
3. Prompt Engineering
4. Answer Evaluation
5. Interview Automation
6. Report Generating
7. Memory Through interview history
============================================================================    
"""


from interview_agent import MockInterviewAgent

def print_Header():
    """
    Function Name : print_header
    """
    
    print("="*80)
    print("                         AI Mock Interview Agent")
    print("                         Text Based Version")
    print("                         Author : Prajwal Pradeep Kadam")
    print("                           Date : 28/12/2026")
    print("="*80)



def main():
    """
    Function Name : main
    Description : Entry Point of the AI Mock Interview Agent Proejt .
    """
    
    print_Header()
    
    print("\n SmartHire AI Mock Interview Agent . ")
    print("This System conducts technical interviews using text input and LLM evaluation.")
    
    print("This Project is design for practical understanding of AI Agent. \n")

    #Accept Student Name 
    student_name = input("Enter Student Name : ")
    
    #If Student Name is empty, use default name
    
    if student_name.strip() == "":
        student_name = "aths"
        
    
    #Create Object of Mock interviewAgent
    agent = MockInterviewAgent(student_name)
    
if __name__ == "__main__":
    main()