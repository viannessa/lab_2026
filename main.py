from fastapi import FastAPI
from fastapi.responses import HTMLResponse # vogliamo le risposte in formato HTML e non in JSON
app = FastAPI()

@app.get("/", response_class = HTMLResponse)
def home ():
    html = """
    <!DOCTYPE>
    <html> 
        <body>
            <h1>Hello World!</h1>
            <p> This is a simple FastAPI app. <p>
        </body>
    </html>
    """
    return html

