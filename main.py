from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Bill Checker API is running!"}

@app.get("/lesco")
def get_lesco_bill(ref_no: str = Query(..., description="Enter your 14-digit reference number")):
    # LESCO official site ka URL
    url = f"https://www.lesco.gov.pk:36269/Modules/CustomerBillN/CheckBill.asp?RefNo={ref_no}"
    
    # Request bhejna
    response = requests.get(url)
    
    # Agar site ne error diya
    if response.status_code != 200:
        return {"error": "Failed to fetch bill. Please check your reference number."}
    
    # Bill page return karna
    return HTMLResponse(content=response.text, status_code=200)
