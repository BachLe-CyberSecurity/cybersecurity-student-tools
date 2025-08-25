import re
import sys

def score_password(pw: str) -> tuple[int, list]:
    tips = []
    score = 0
    length = len(pw)

    if length >= 12: 
        score += 2
    elif length >= 8: 
        score += 1
    else: 
        tips.append("Use at least 12 characters.")

    if re.search(r"[a-z]", pw): 
        score += 1
    else: 
        tips.append("Add lowercase letters.")

    if re.search(r"[A-Z]", pw): 
        score += 1
    else: 
        tips.append("Add uppercase letters.")

    if re.search(r"\d", pw): 
        score += 1
    else: 
        tips.append("Add numbers.")

    if re.search(r"[^\w\s]", pw): 
        score += 1
    else: 
        tips.append("Add symbols (e.g., !@#$).")

    if re.search(r"(.)\1\1", pw):
        tips.append("Avoid repeating the same character 3+ times.")

    common = ["password","123456","qwerty","letmein","admin"]
    if pw.lower() in common:
        tips.append("Don't use common passwords.")

    return score, tips

def label(score: int) -> str:
    return ["Very Weak","Weak","Okay","Good","Strong","Very Strong"][min(score,5)]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python password_checker.py <password>")
        sys.exit(1)
    pw = sys.argv[1]
    score, tips = score_password(pw)
    print(f"Score: {score}/5 \u2192 {label(score)}")
    if tips:
        print("Tips:")
        for t in tips: 
            print(f"- {t}")
