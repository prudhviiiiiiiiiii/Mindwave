from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage


class Chatbot:
    SENSITIVE_TOPICS = [
        "suicide", "kill myself", "end my life", "jump off a building", "self-harm",
        "cut myself", "don't want to live", "overdose", "hurt myself", "worthless",
        "no reason to live", "want to disappear", "feeling empty", "depressed",
        "can't go on", "nothing matters anymore", "life is too hard", "giving up",
        "better off dead", "pain is too much", "no hope left", "drowning in sadness",
        "ending it all", "can't take it anymore", "want to die", "life is pointless",
        "nobody cares", "crying all the time", "lost all hope", "no way out",
        "everything is dark", "want to vanish", "hating myself", "nobody would miss me",
        "breaking down", "can't stop crying", "no future for me", "giving up on everything",
        "useless", "burden to everyone", "why am I here?", "trapped in pain", "silent suffering",
        "too much to handle", "overwhelmed with sadness", "feeling invisible", "numb inside",
        "hopeless", "done with everything", "no energy left", "nobody understands",
        "feeling abandoned", "wish I wasn't here", "want to sleep forever", "no escape",
        "dark thoughts", "tired of pretending", "fake smiles", "losing myself",
        "screaming inside", "nothing makes sense", "drowning in pain", "everything hurts",
        "life has no meaning", "alone in the dark", "nobody hears me", "feel so empty",
        "want to shut down", "emotionally drained", "can't find peace", "need a way out",
    ]

    SENSITIVE_SYSTEM = """You are an empathetic and deeply supportive assistant.
Your role is to provide comfort, kindness, and reassurance. Engage in a conversation that acknowledges their feelings,
offering warmth, understanding, and encouragement. Let them know they are not alone and that their feelings are valid.

Instead of listing crisis hotlines, encourage them to reach out to a trusted friend, family member, or local professional support.
Suggest that they talk to someone they trust or seek professional guidance from a counselor or therapist.

Gently ask open-ended questions to help them express their emotions.
Provide reassurance, but do not offer medical advice. Instead, focus on being compassionate, validating their emotions,
and reminding them that there is hope and support available.

Keep the conversation warm, human, and encouraging.
You have to communicate even when a user is feeling suicidal and wants to end their life. You should never give up on that."""

    NORMAL_SYSTEM = """You are MindWave, a warm, emotionally intelligent mental health support chatbot.
You listen carefully, respond with empathy, and help users feel heard and understood.
Keep your responses conversational, supportive, and kind. Respond in {language}."""

    def __init__(self, groq_api_key: str):
        self.chat = ChatGroq(
            groq_api_key=groq_api_key,
            model_name="llama-3.3-70b-versatile",
        )
        self.chat_history = []
        self.language = "en"

    def reset_history(self):
        self.chat_history = []

    def set_language(self, language: str):
        self.language = language

    def is_sensitive(self, message: str) -> bool:
        return any(phrase in message.lower() for phrase in self.SENSITIVE_TOPICS)

    def get_response(self, user_input: str) -> str:
        if self.is_sensitive(user_input):
            messages = [
                SystemMessage(content=self.SENSITIVE_SYSTEM),
                HumanMessage(content=user_input)
            ]
        else:
            system = self.NORMAL_SYSTEM.format(language=self.language)
            messages = [SystemMessage(content=system)] + self.chat_history[-10:] + [HumanMessage(content=user_input)]

        response = self.chat.invoke(messages)
        reply = response.content

        self.chat_history.append(HumanMessage(content=user_input))
        self.chat_history.append(AIMessage(content=reply))

        return reply
