SYSTEM_PROMPT_V1 = """אתה מומחה בפקודות CLI.
המר את ההוראה הבאה לפקודה מדויקת.
החזר רק את הפקודה עצמה בלבד, ללא הסברים או טקסט נוסף.

מערכת הפעלה: {os_type}
הוראה: {user_input}
פקודה:
"""

def get_prompt(user_input: str, os_type: str) -> str:
    """
    מחזיר פרומפט מעוצב
    
    Args:
        user_input: ההוראה מהמשתמש
        os_type: מערכת הפעלה (Windows/Linux/macOS)
    
    Returns:
        str: הפרומפט המעוצב
    """
    return SYSTEM_PROMPT_V1.format(os_type=os_type, user_input=user_input)
