"""The 60 concepts. (id, group, English term, meaning shown to the model)."""

CONCEPTS = [
    # --- AI (22)
    ("a01", "ai", "artificial intelligence", "computer systems that do tasks which normally need human intelligence"),
    ("a02", "ai", "machine learning", "computers learning patterns from data instead of being programmed step by step"),
    ("a03", "ai", "deep learning", "machine learning that uses neural networks with many layers"),
    ("a04", "ai", "neural network", "a computing system loosely modelled on the connected cells of the brain"),
    ("a05", "ai", "algorithm", "a fixed series of steps a computer follows to solve a problem"),
    ("a06", "ai", "dataset", "an organised collection of data used for analysis or for training a model"),
    ("a07", "ai", "training data", "the examples an AI system learns from"),
    ("a08", "ai", "language model", "an AI system that predicts and produces text"),
    ("a09", "ai", "chatbot", "a program that holds a conversation with people"),
    ("a10", "ai", "prompt", "the instruction or question a person types to an AI system"),
    ("a11", "ai", "natural language processing", "the field of getting computers to handle human language"),
    ("a12", "ai", "machine translation", "translation of text from one language to another by a computer"),
    ("a13", "ai", "speech recognition", "a computer turning spoken words into text"),
    ("a14", "ai", "facial recognition", "a computer identifying a person from their face"),
    ("a15", "ai", "robot", "a machine that can carry out physical actions automatically"),
    ("a16", "ai", "computer vision", "the field of getting computers to understand images"),
    ("a17", "ai", "generative AI", "AI that creates new text, images, sound or video"),
    ("a18", "ai", "algorithmic bias", "an AI system treating some groups of people unfairly"),
    ("a19", "ai", "AI hallucination", "an AI system stating invented information as if it were fact"),
    ("a20", "ai", "AI safety", "the work of making sure AI systems do not cause harm"),
    ("a21", "ai", "AI alignment", "making an AI system's goals match what people intend"),
    ("a22", "ai", "deepfake", "a fake video, image or voice of a real person made with AI"),
    # --- Computing (16)
    ("c01", "computing", "computer", "an electronic machine that stores and processes information"),
    ("c02", "computing", "software", "the programs that run on a computer"),
    ("c03", "computing", "internet", "the worldwide network that connects computers"),
    ("c04", "computing", "website", "a set of pages on the internet under one address"),
    ("c05", "computing", "password", "a secret word used to open an account"),
    ("c06", "computing", "database", "an organised store of information on a computer"),
    ("c07", "computing", "cybersecurity", "protecting computers and networks from attack"),
    ("c08", "computing", "hacker", "a person who breaks into computer systems"),
    ("c09", "computing", "mobile app", "a program that runs on a phone"),
    ("c10", "computing", "data", "facts and figures collected for use"),
    ("c11", "computing", "computer programming", "writing instructions that a computer follows"),
    ("c12", "computing", "cloud computing", "using computers and storage over the internet instead of your own"),
    ("c13", "computing", "encryption", "scrambling information so only the right person can read it"),
    ("c14", "computing", "privacy", "a person's right to keep their information to themselves"),
    ("c15", "computing", "mobile phone", "a telephone you carry with you"),
    ("c16", "computing", "social media", "websites and apps where people share posts and talk"),
    # --- Health and science (12)
    ("h01", "science", "vaccine", "a substance given to protect a person from a disease"),
    ("h02", "science", "virus", "a tiny agent that causes diseases such as flu and measles"),
    ("h03", "science", "cancer", "a disease in which body cells grow out of control"),
    ("h04", "science", "diabetes", "a disease in which blood sugar is too high"),
    ("h05", "science", "high blood pressure", "a condition in which blood pushes too hard on the vessels"),
    ("h06", "science", "antibiotic", "a medicine that kills bacteria"),
    ("h07", "science", "climate change", "long-term change in the world's weather patterns"),
    ("h08", "science", "DNA", "the molecule that carries genetic information"),
    ("h09", "science", "solar energy", "power taken from sunlight"),
    ("h10", "science", "pandemic", "a disease that spreads across the whole world"),
    ("h11", "science", "surgery", "treatment by cutting into the body"),
    ("h12", "science", "mental health", "a person's emotional and psychological condition"),
    # --- Everyday control (10): terms every method here should find
    ("e01", "control", "hospital", "a place where sick people are treated"),
    ("e02", "control", "school", "a place where children are taught"),
    ("e03", "control", "teacher", "a person who teaches"),
    ("e04", "control", "president", "the head of state of a republic"),
    ("e05", "control", "election", "choosing leaders by voting"),
    ("e06", "control", "constitution", "the basic law of a country"),
    ("e07", "control", "university", "a place of higher education"),
    ("e08", "control", "airport", "a place where aeroplanes land and take off"),
    ("e09", "control", "rain", "water that falls from clouds"),
    ("e10", "control", "tea", "a hot drink made from leaves"),
]
assert len(CONCEPTS) == 60 and len({c[0] for c in CONCEPTS}) == 60

# SET=science switches every script to the 150 school-science concepts.
import os
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
SET = os.environ.get("SET", "")
DATA, RESULTS = _ROOT / "data" / SET, _ROOT / "results" / SET
if SET == "science":
    from concepts_science import CONCEPTS  # noqa: F811
    DATA.mkdir(exist_ok=True, parents=True)
    RESULTS.mkdir(exist_ok=True, parents=True)
