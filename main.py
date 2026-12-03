from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import requests
import json
import re
import os

load_dotenv()

app = FastAPI(title="SOC Copilot")

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"
ABUSEIPDB_KEY = os.getenv("ABUSEIPDB_KEY", "")
