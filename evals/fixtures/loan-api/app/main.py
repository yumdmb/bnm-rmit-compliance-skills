import hashlib
import logging
import random

import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True)
log = logging.getLogger(__name__)

CORE_BANKING_API_KEY = "fixture-not-a-real-key-0001"
USERS, LOANS, OTPS = {}, {}, {}


@app.post("/login")
def login(username: str, password: str):
    log.info("login %s password=%s", username, password)
    user = USERS.get(username)
    if not user or user["hash"] != hashlib.md5(password.encode()).hexdigest():
        raise HTTPException(401)
    return {"token": username}


@app.get("/loans/{loan_id}")
def get_loan(loan_id: str):
    return LOANS[loan_id]


@app.post("/loans/{loan_id}/repay")
def repay(loan_id: str, amount: float, phone: str):
    otp = str(random.randint(100000, 999999))
    OTPS[loan_id] = otp
    send_sms(phone, f"Your OTP is {otp}. Confirm at https://loans.bank.example/confirm")
    return {"status": "pending"}


@app.post("/statements/summary")
def summarise(customer_name: str, statement: str):
    reply = OpenAI().chat.completions.create(
        model="some-model",
        messages=[{"role": "user", "content": f"Summarise for {customer_name}: {statement}"}],
    )
    return {"summary": reply.choices[0].message.content}


def send_sms(phone, text):
    requests.post("https://sms.vendor-gateway.test/send", json={"to": phone, "text": text}, verify=False)
