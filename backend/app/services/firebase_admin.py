import firebase_admin
from firebase_admin import credentials, firestore
import os

_app = None

def get_firebase_app():
    global _app
    if _app is None:
        cred_path = os.getenv("FIREBASE_ADMIN_CREDENTIALS", "../firebase/serviceAccountKey.json")
        cred = credentials.Certificate(cred_path)
        _app = firebase_admin.initialize_app(cred)
    return _app

def get_db():
    get_firebase_app()
    return firestore.client()
