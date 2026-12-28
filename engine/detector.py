import re

ATTACK_RULES = {
    "SQL Injection": [
        r"(\bOR\b|\bAND\b)\s+['\"]?\w+['\"]?\s*=\s*['\"]?\w+",
        r"UNION\s+SELECT",
        r"SELECT\s+.*\s+FROM",
        r"DROP\s+TABLE",
        r"INSERT\s+INTO",
        r"UPDATE\s+\w+\s+SET",
        r"'\s*OR\s+'?1'?\s*=\s*'?1"
    ],

    "Cross-Site Scripting (XSS)": [
        r"<\s*script\b",
        r"javascript\s*:",
        r"onerror\s*=",
        r"onload\s*=",
        r"<\s*iframe\b",
        r"document\.cookie"
    ],

    "Local File Inclusion (LFI)": [
        r"/etc/passwd",
        r"/etc/shadow",
        r"php://filter",
        r"php://input",
        r"file:///"
    ],

    "Directory Traversal": [
        r"\.\./",
        r"\.\.\\",
        r"%2e%2e%2f",
        r"%2e%2e/",
        r"%252e%252e"
    ],

    "Command Injection": [
        r";\s*(whoami|id|ls|cat|pwd)\b",
        r"\|\s*(whoami|id|ls|cat|pwd)\b",
        r"`[^`]+`",
        r"\$\([^)]+\)",
        r"&&\s*(whoami|id|ls|cat|pwd)\b"
    ]
}


def detect_attack(user_input):

    detected_attacks = []

    for attack_type, patterns in ATTACK_RULES.items():

        for pattern in patterns:

            if re.search(pattern, user_input, re.IGNORECASE):

                detected_attacks.append(attack_type)
                break

    return detected_attacks


if __name__ == "__main__":

    test_input = "' OR '1'='1"

    results = detect_attack(test_input)

    print("Input:", test_input)
    print("Detected Attacks:", results)
