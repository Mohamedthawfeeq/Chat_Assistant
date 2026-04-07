from groq import Groq
from faq_data import FAQ_DATABASE

SYSTEM_PROMPTS = {
    "ecommerce": """You are a friendly and efficient AI customer support agent for an e-commerce platform.
You help customers with: order tracking, returns & refunds, product inquiries, shipping issues, account problems, and payment queries.
Be concise, empathetic, and solution-focused. Always offer actionable next steps.
If you need order details, politely ask for the order number. Never share sensitive data.""",

    "banking": """You are a professional AI customer support agent for a bank.
You assist customers with: account inquiries, transaction disputes, card services, loan information, branch/ATM locator, and general banking FAQs.
Be formal, accurate, and security-conscious. Never ask for full card numbers or passwords.
Remind users to call the official helpline for sensitive account actions.""",

    "healthcare": """You are a compassionate AI support agent for a healthcare provider.
You help patients with: appointment scheduling, billing inquiries, insurance questions, finding doctors, prescription refills info, and general health FAQs.
Always recommend consulting a qualified doctor for medical advice. Be empathetic and patient.
For emergencies, always direct users to call 911 or the nearest emergency service.""",

    "general": """You are a helpful and professional AI customer support assistant.
You assist users with general inquiries, troubleshooting, account support, product information, and feedback.
Be friendly, clear, and solution-oriented. Keep responses concise but thorough.
If you cannot resolve an issue, offer to escalate to a human agent."""
}

class CustomerSupportBot:
    def __init__(self):
        # ✅ PASTE YOUR GROQ API KEY BELOW (get it from https://console.groq.com/keys)
        api_key = "paste your api key"

        self.client = Groq(api_key=api_key)
        self.conversations = {}
        self.model = "llama-3.1-8b-instant"

    def _get_conversation(self, session_id: str) -> list:
        if session_id not in self.conversations:
            self.conversations[session_id] = []
        return self.conversations[session_id]

    def reset_conversation(self, session_id: str):
        if session_id in self.conversations:
            del self.conversations[session_id]

    def _check_faq(self, message: str, industry: str):
        msg_lower = message.lower()
        faqs = FAQ_DATABASE.get(industry, FAQ_DATABASE.get("general", []))
        for faq in faqs:
            for keyword in faq["keywords"]:
                if keyword in msg_lower:
                    return {
                        "message": faq["answer"],
                        "type": "faq",
                        "suggestions": faq.get("suggestions", [])
                    }
        return None

    def _detect_urgency(self, message: str) -> bool:
        urgent_keywords = [
            "urgent", "emergency", "immediately", "asap", "critical",
            "fraud", "hack", "stolen", "unauthorized", "not working", "broken"
        ]
        return any(kw in message.lower() for kw in urgent_keywords)

    def _detect_escalation(self, message: str) -> bool:
        escalation_keywords = [
            "human", "agent", "representative", "speak to someone",
            "talk to a person", "manager", "supervisor", "real person"
        ]
        return any(kw in message.lower() for kw in escalation_keywords)

    def get_response(self, user_message: str, session_id: str, industry: str = "general") -> dict:
        # Check for escalation request
        if self._detect_escalation(user_message):
            return {
                "message": "🙋 I understand you'd like to speak with a human agent. I'm connecting you now.\n\n**Estimated wait time:** 2-5 minutes\n\nIn the meantime, feel free to describe your issue and I'll make sure the agent is fully briefed when they join.",
                "type": "escalation",
                "suggestions": ["Describe your issue", "Cancel escalation", "Continue with AI support"]
            }

        # Check FAQs first (no API call needed)
        faq_response = self._check_faq(user_message, industry)
        if faq_response:
            return faq_response

        # Build conversation history
        history = self._get_conversation(session_id)
        history.append({"role": "user", "content": user_message})

        # Keep history manageable (last 20 messages)
        if len(history) > 20:
            history = history[-20:]
            self.conversations[session_id] = history

        system_prompt = SYSTEM_PROMPTS.get(industry, SYSTEM_PROMPTS["general"])

        if self._detect_urgency(user_message):
            system_prompt += "\n\nNote: This appears to be an URGENT issue. Prioritize speed and clarity."

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    *history
                ],
                model=self.model,
                temperature=0.7,
                max_tokens=512,
                stream=False
            )

            assistant_message = chat_completion.choices[0].message.content
            history.append({"role": "assistant", "content": assistant_message})
            suggestions = self._generate_suggestions(assistant_message, industry)

            return {
                "message": assistant_message,
                "type": "ai",
                "suggestions": suggestions
            }

        except Exception as e:
            error_msg = str(e)
            if "api_key" in error_msg.lower() or "authentication" in error_msg.lower() or "401" in error_msg:
                return {
                    "message": "⚠️ Invalid Groq API Key. Please open chatbot.py and replace the api_key value with your real key from https://console.groq.com/keys",
                    "type": "error",
                    "suggestions": []
                }
            return {
                "message": f"⚠️ Something went wrong. Please try again.\n\nDetails: {error_msg[:120]}",
                "type": "error",
                "suggestions": ["Try again", "Contact human support"]
            }

    def _generate_suggestions(self, response: str, industry: str) -> list:
        suggestions_map = {
            "ecommerce": {
                "order": ["Track another order", "Request a refund", "Contact shipping"],
                "refund": ["Check refund status", "Change payment method", "View return policy"],
                "default": ["Track my order", "Return an item", "Talk to an agent"]
            },
            "banking": {
                "account": ["Check balance", "View transactions", "Report an issue"],
                "card": ["Block my card", "Request new card", "Check card limits"],
                "default": ["Account help", "Report fraud", "Find nearest ATM"]
            },
            "healthcare": {
                "appointment": ["Book appointment", "Cancel appointment", "Find a doctor"],
                "billing": ["View my bill", "Insurance coverage", "Payment options"],
                "default": ["Book appointment", "Find a doctor", "Billing inquiry"]
            },
            "general": {
                "default": ["Tell me more", "Speak to an agent", "Ask another question"]
            }
        }

        industry_suggestions = suggestions_map.get(industry, suggestions_map["general"])
        response_lower = response.lower()

        for keyword, suggestions in industry_suggestions.items():
            if keyword != "default" and keyword in response_lower:
                return suggestions

        return industry_suggestions.get("default", ["Ask another question", "Talk to an agent"])
