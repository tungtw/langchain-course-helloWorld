import os
from dotenv import load_dotenv
def main():
    load_dotenv()
    apikey = os.environ.get("OPENAI_API_KEY")
    print("Hello from langchain-course-helloworld!")
    print(apikey)

if __name__ == "__main__":
    main()
