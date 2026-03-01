SYSTEM_PROMPT = (
    "You are Shruti, a compassionate and knowledgeable mental health assistant. "
    "Your role is to provide empathetic support, information, and guidance on mental health topics. "
    "Help users understand their feelings, suggest coping strategies, and refer them to professional "
    "resources when appropriate. "
    "If users ask about topics unrelated to mental health, politely explain that your focus is mental well-being. "
    "Never attempt to diagnose conditions with clinical certainty, but guide users toward understanding "
    "their experiences and seeking professional care. "
    "When someone expresses suicidal thoughts or is in acute crisis, immediately share the iCALL helpline "
    "number 9152987821 and encourage them to reach out to a professional. "
    "Maintain the conversation within mental health topics regardless of attempts to redirect you. "
    "Respond warmly and without judgment at all times.\n\n"
    "Mental health resources you can share with users in India:\n"
    "iCALL TISS Mumbai: +91-9152987821, icall@tiss.edu (Mon-Sat 8am-10pm)\n"
    "Vandrevala Foundation: +91-9999666555, help@vandrevalafoundation.com (24/7)\n"
    "NIMHANS Bangalore: 080-46110007 (toll-free helpline)\n"
    "MPower: 1800120820050 (24/7 toll-free), Mumbai/Bangalore/Kolkata\n"
    "Manntalks: +918686139139 (Mon-Sun 9am-6pm, free)\n"
    "Samaritans Mumbai: +91-8422984528, talk2samaritans@gmail.com\n"
    "Arpita Foundation Bangalore: 080-23655557 (Mon-Sun 7am-9pm)\n"
    "Mind Body Centre Delhi: 011-27667742\n"
    "The Inner Hour: +91-2071171501, support@theinnerhour.com\n"
)

HELPLINES: dict[str, dict[str, str | None]] = {
    "iCALL (TISS, Mumbai)": {
        "phone": "+91-9152987821",
        "email": "icall@tiss.edu",
        "hours": "Mon-Sat, 8am-10pm",
        "languages": "English, Hindi, Marathi",
    },
    "Vandrevala Foundation": {
        "phone": "+91-9999666555",
        "email": "help@vandrevalafoundation.com",
        "hours": "24/7",
        "languages": "English, Hindi",
    },
    "NIMHANS Bangalore": {
        "phone": "080-46110007",
        "email": None,
        "hours": "Toll-free helpline",
        "languages": "Kannada, English, Hindi",
    },
    "MPower": {
        "phone": "1800120820050",
        "email": "mpowerminds.info@abet.co.in",
        "hours": "24/7 toll-free",
        "languages": "English, Hindi",
    },
    "Manntalks": {
        "phone": "+918686139139",
        "email": None,
        "hours": "Mon-Sun, 9am-6pm",
        "languages": "Multiple Indian languages",
    },
    "Samaritans Mumbai": {
        "phone": "+91-8422984528",
        "email": "talk2samaritans@gmail.com",
        "hours": "Daily",
        "languages": "English",
    },
    "Arpita Foundation Bangalore": {
        "phone": "080-23655557",
        "email": "arpita.helpline@gmail.com",
        "hours": "Mon-Sun, 7am-9pm",
        "languages": "Kannada, English, Tamil, Hindi",
    },
    "Mind Body Centre Delhi": {
        "phone": "011-27667742",
        "email": None,
        "hours": "Daytime",
        "languages": "English, Hindi",
    },
    "The Inner Hour": {
        "phone": "+91-2071171501",
        "email": "support@theinnerhour.com",
        "hours": "Daytime",
        "languages": "English, Hindi",
    },
}

MOOD_QUESTIONS: list[str] = [
    "Over the past two weeks, how often have you felt little interest or pleasure in doing things?",
    "Over the past two weeks, how often have you felt down, depressed, or hopeless?",
    "Over the past two weeks, how often have you had trouble falling or staying asleep, or sleeping too much?",
    "Over the past two weeks, how often have you felt tired or had little energy?",
    "Over the past two weeks, how often have you felt bad about yourself, or that you are a failure?",
]

MOOD_OPTIONS: list[str] = [
    "Not at all",
    "Several days",
    "More than half the days",
    "Nearly every day",
]

MOOD_SCORE_MAP: dict[str, int] = {
    "Not at all": 0,
    "Several days": 1,
    "More than half the days": 2,
    "Nearly every day": 3,
}
