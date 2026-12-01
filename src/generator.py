
from google import genai
from config import GOOGLE_API_KEY


class AnswerGenerator:

    def __init__(self):
        self.client = genai.Client(api_key=GOOGLE_API_KEY)
        self.model = "gemini-3.5-flash-lite"

        print("Gemini answer generator initialized!")

    def generate_answer(self, question, retrieved_documents):

        # 1. Check whether relevant documents were found
        if not retrieved_documents:
            return (
                "The information is unavailable "
                "in the company documents."
            )

        # 2. Prepare context and source information
        context = ""
        sources = []

        for index, item in enumerate(retrieved_documents, start=1):

            file_name = item["metadata"]["file_name"]
            chunk_index = item["metadata"]["chunk_index"]
            content = item["content"]

            context += (
                f"\nSource {index}: {file_name}\n"
                f"Chunk number: {chunk_index + 1}\n"
                f"Content: {content}\n"
            )

            source_info = (
                f"- **{file_name}** "
                f"(Chunk {chunk_index + 1})"
            )

            if source_info not in sources:
                sources.append(source_info)

        # 3. Create the prompt
        prompt = f"""
        You are a Company Knowledge Assistant.

        Answer the user's question using ONLY the
        information provided in the context below.

        Rules:
        1. Do not invent information.
        2. If the answer is not in the context,
           reply exactly:
           The information is unavailable.
        3. Give clear and simple answers.
        4. Do not create your own sources.
        5. Answer only what the user has asked.

        CONTEXT:
        {context}

        USER QUESTION:
        {question}

        ANSWER:
        """

        # 4. Generate answer using Gemini
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        answer = response.text

        if not answer:
            return "Unable to generate an answer."

        answer = answer.strip()

        # 5. Hide sources when information is unavailable
        unavailable_phrases = [
            "the information is unavailable",
            "information is unavailable",
            "i could not find relevant information"
        ]

        if any(
            phrase in answer.lower()
            for phrase in unavailable_phrases
        ):
            return answer

        # 6. Attach unique source information
        source_section = "\n\n**Sources:**\n"
        source_section += "\n".join(sources)

        return answer + source_section
