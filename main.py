import time
import requests
import random

loggedIn = False
authAttempts = {
    "usernameAuthAttempt": "0",
    "passwordAuthAttempt": "0",
}

userPassSignedIn = {
    "usernameIsSignedIn": False,
    "passwordIsSignedIn": False,
}

loginDetails = {
    "username": "blank",
    "password": "blank",
}

print("####################################################################")
print("######|                                                      |######")
print("######|              User Auth API - v1.0.0                  |######")
print("######|                                                      |######")
print("####################################################################")