from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse # vogliamo le risposte in formato HTML e non in JSON
from fastapi.templating import Jinja2Templates #serve per permettere a jinja2 di leggere i file esterni
from fastapi.staticfiles import StaticFiles # serve per montare la cartella static
from typing import Annotated
from pydantic import Field, BaseModel
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name= "static")
# serve  a recuperare i file statici che saranno visualizzabili nel web
templates = Jinja2Templates(directory = "templates")
# qui stiamo dicendo che tutti i file html si trovano in una cartella chiamata templates


#creiamo un modello per rappresentare un prodotto con inclusa la validazione avanzata
class Product(BaseModel):
    name: Annotated[str, Field(min_lenght=3, max_lenght=30)]
    price: Annotated[float, Field(gt=0)]
    location: Annotated[str, Field(min_lenght=2)]

#product = Product.model_validate(name = "Notebook Dell", price = 29999.99, location= "Cagliari
@app.get("/", response_class = HTMLResponse) #response_class specifica che il risultato sarà un HTML
def home (request: Request):

    return templates.TemplateResponse(
        request = request,
        name = "home.html",
        context={"text": "Welcome to the store!"}
    )
# creiamo una lista di prodotti fittizi da mostrare nella pagine web
products = [
    {"id": 1, "name": "Product 1", "price": 10.99, "location": "Cagliari"},
    {"id": 2, "name": "Product 2", "price": 19.99, "location": "Sassari"},
    {"id": 3, "name": "Product 3", "price": 5.99, "location": "Nuoro"},
    {"id": 4, "name": "Product 4", "price": 15.99, "location": "Oristano"},

]
#aggiungiamo una nuova pagina al nostro sito web per mostrare i prodotti
@app.get("/products", response_class=HTMLResponse)
def products_list(request: Request):
    return templates.TemplateResponse(
        request = request,
        name = "products.html",
        context = {"products": products}
    )

#aggiungiamo una nuova pagina al nostro sito web per inserire nuovi prodotti
@app.get("/product_form", response_class= HTMLResponse)
def add_product(request: Request):

    return templates.TemplateResponse(
        request =request,
        name = "produtc_form.html"
    )
#per l'inserimento dei nuovi prodotti, creiamo una nuova funzione
@app.post("/insert_product")
def insert_product(
    product: Annotated[Product, Form()]
):

    products.append(product)
    return "Product added successfully"

@app.post("/insert_product_json")
def insert_product_json(
    product : Product
):
    print(product)