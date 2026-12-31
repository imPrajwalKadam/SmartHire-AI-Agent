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

from questions import questions

from ReportsGenerator import save_report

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


def show_menu():
    """
    Function name : show_menu
    Description : Display interview model option to user
    """
    print("\n select interview Mode:")
    print("1. Start Full interview ")
    print("2. Start topic-wise interview")
    print("3. Exit")
    
    
    
def get_available_topics():
    """
    Function name: get_available_topics
    Description : Extract unique topics from the question bank
    return value : List of available topics 
    """
    
    topic = []
    #traverse all questions an d collect unique topics
    for item in questions:
        if item['topic'] not in topic:
            topic.append(item['topic'])
            
    return topic


def start_interview(agent, selected_questions):
    """
    Function Name : start_interview
    Description   : Conducts the interview by asking selected questions.
    Parameters    :
        agent              : Object of MockInterviewAgent class
        selected_questions : List of questions selected for interview
    """


    # Ask questions one by one
    for index, item in enumerate(selected_questions, start=1):
        topic = item["topic"]
        question = item["question"]


        print("\n" + "=" * 70)
        print(f"Question {index}")
        print("Topic    :", topic)
        print("Question :", question)
        print("=" * 70)


        # Accept student's answer through text input
        answer = input("\nEnter your answer:\n")


        # Handle empty answer case
        if answer.strip() == "":
            answer = "Student did not provide any answer."


        print("\nEvaluating your answer using LLM...")
        print("Please wait while AI Interview Agent is analyzing your response.")


        # Send question and answer to AI Agent for evaluation
        evaluation = agent.eveluate_answer(topic, question, answer)
        
        print("\nEvaluate Result : ")
        
        print("-" *70)
        print(evaluation)
        print("-" *70)
        #Ask user whether to continue or stop interview         
        choice = input("\n Do you want to continue ? yes/no: ")
        
        if choice.lower() != "yes":
            break
            
    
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
    print(f"\nWelcome {student_name} to AI mock interview")
    print("The interview evaluate your technical answer using LLM")
    
    
    while True:
        show_menu()


        choice = input("\nEnter your choice: ")


        # Full interview mode
        if choice == "1":
            start_interview(agent, questions)


            # Generate final report after interview completion
            report = agent.generate_final_report()
            print(report)


            # Save final report into reports folder
            filename = save_report(student_name, report)


            print("\nInterview completed successfully.")
            print("Final report generated successfully.")
            print("Report saved at:", filename)


            break


        # Topic-wise interview mode
        elif choice == "2":
            topics = get_available_topics()


            print("\nAvailable Topics:")

            print("\nAvailable Topics:")


            # Display available topics
            for index, topic in enumerate(topics, start=1):
                print(f"{index}. {topic}")


            try:
                topic_choice = int(input("\nSelect topic number: "))


                # Validate topic choice
                if topic_choice < 1 or topic_choice > len(topics):
                    print("\nInvalid topic number. Please try again.")
                    continue


                selected_topic = topics[topic_choice - 1]


                selected_questions = []


                # Select questions matching selected topic
                for item in questions:
                    if item["topic"] == selected_topic:
                        selected_questions.append(item)


                print(f"\nYou selected topic: {selected_topic}")


                start_interview(agent, selected_questions)


                # Generate final report
                report = agent.generate_final_report()
                print(report)


                # Save final report
                filename = save_report(student_name, report)


                print("\nInterview completed successfully.")

                filename = save_report(student_name, report)


                print("\nInterview completed successfully.")
                print("Final report generated successfully.")
                print("Report saved at:", filename)


                break


            except ValueError:
                print("\nInvalid input. Please enter a valid number.")
            # Exit option
        elif choice == "3":
            print("\AI Mock Interview Agent.")
            break


        # Invalid menu option
        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()