import os
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


def main():
    print("Hello from langchain-course!")
    information = """My name is Severyn. I am 20 years old, and I live in Lviv, Ukraine. I am a software engineer, and I enjoy learning about new technologies and improving my programming skills. In my free time, I like working on personal coding projects and exploring different programming languages. I am especially interested in software development, artificial intelligence, and modern web technologies. I enjoy solving challenging problems because they help me think creatively and improve my logical thinking.
                    Besides programming, I like spending time with my friends and family. 
                    I also enjoy listening to music, watching movies, and reading articles about technology and innovation. Staying active is important to me, 
                    so I try to exercise regularly and spend time outdoors whenever I can. 
                    My goal is to become an experienced software engineer and work on projects that make people's lives easier. 
                    I believe that continuous learning, hard work, and curiosity are the keys to achieving success in my career."""

    summary_template = """
                    Summarize the following information: {information}
                    Give one interesting fact about the person.
                    """

    summary_prompt = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=os.environ.get("GOOGLE_API_KEY"),
        temperature=0.0,
    )
    chain = summary_prompt | llm
    response = chain.invoke({"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
