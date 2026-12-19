"""Model answers whose samples show a different or much wider meaning than the concept.
Read by Claude from 8 samples each; the founder's reading overrides these."""
OTHER_MEANING = {
    ("a04", "shabakad dareemeyaal"): "nerves in the body, not computing",
    ("a04", "shabakad dareemeyaasha"): "nerves or sensors",
    ("a06", "xog ururin"): "collecting information",
    ("a06", "xogta"): "information in general",
    ("a07", "xogta tababarka"): "details about a training course (1 of 5 samples is AI)",
    ("a10", "amar"): "an order or command",
    ("a10", "prompt"): "English text, not Somali use",
    ("a22", "muuqaal been abuur"): "any fake video, long before deepfakes",
    ("c02", "barnaamij"): "any programme",
    ("h10", "faafa"): "the verb 'spreads'",
    ("h10", "aafo"): "any disaster",
}
