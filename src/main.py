import gradio as gr 
import requests 
import time 

GEMINI_API_KEY = "**************************" 

def text_to_cli(user_input, os_type): 
    """Converts natural language text to a CLI command""" 
    print(f"--> Starts a request for: {user_input}") 
    prompt = f"""You are an expert in CLI commands. Convert the following instruction to an exact command. 
Return only the command itself, without explanations or Additional text. 

Operating system: {os_type}
Instruction: {user_input} 

Command:"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}" 
    headers = { 'Content-Type': 'application/json' } 
    data = {  "contents": [{ "parts": [{"text": prompt}] }] } 

    max_retries = 3 

    for attempt in range(max_retries): 
        try: 
            print("--> Sending a direct request to Gemini...") 
            response = requests.post(url, headers=headers, json=data, timeout=35) 
            
            if response.status_code == 503: 
                print("--> Server busy (503), Waiting 2 seconds and trying again...") 
                time.sleep(2) 
                continue
                
            response.raise_for_status() 
            
            print("--> Response received from Gemini!") 
            result = response.json() 
            
            command = result['candidates'][0]['content']['parts'][0]['text'].strip() 
            command = command.replace('```bash', '').replace('```', '').replace('shell', '').strip() 
            
            return f"✅ {command}" 
            
        except requests.exceptions.Timeout: 
            print("--> Error: The request took more than 30 seconds.") 
            if attempt == max_retries - 1:
                return "❌ Error: Google servers are currently busy (Timeout). Please try again later." 
        except Exception as e: 
            print(f"--> General error: {str(e)}") 
            return f"❌ Error: {str(e)}"     
    return "❌ Error: Google servers are currently busy (503). Please try again in a few minutes." 


# Gradio interface
with gr.Blocks(title="CLI Agent") as demo: 
    gr.Markdown(" # 🤖 CLI Agent - מתרגם טקסט לפקודות") 
    gr.Markdown("הזן הוראה בשפה טבעית וקבל פקודת CLI מוכנה להרצה במערכת הפעלה שבחרת.") 
    
    with gr.Row(): 
        with gr.Column(): 
            user_input = gr.Textbox( 
                label="ההוראה שלך", 
                placeholder="לדוגמה: הצג את כל הקבצים בתיקייה הנוכחית", 
                lines=3 
            ) 
            os_dropdown = gr.Dropdown( 
                choices=["Linux", "Windows", "macOS"], 
                value="Windows", 
                label="מערכת הפעלה" 
            ) 
            submit_btn = gr.Button("🚀 המר לפקודה", variant="primary") 
        
        with gr.Column(): 
            output = gr.Textbox(label="פקודת CLI", lines=3) 
    
    submit_btn.click(fn=text_to_cli, inputs=[user_input, os_dropdown], outputs=output) 
    
    gr.Examples( 
        examples=[ 
            ["הצג את כל הקבצים בתיקייה הנוכחית", "Windows"], 
            ["מחק קובץ בשם test.txt", "Windows"], 
            ["צור תיקייה חדשה בשם projects", "Windows"], 
            ["הצג את השימוש בדיסק", "Windows"] 
        ], 
        inputs=[user_input, os_dropdown] 
    ) 

if __name__ == "__main__": 
    demo.launch()