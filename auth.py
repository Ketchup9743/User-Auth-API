import time
import requests
import random
import subprocess
import sys

rateLimit = 5

loggedIn = False
authAttempts = {
    "usernameAuthAttempt": 0,
    "passwordAuthAttempt": 0,
}

userPassSignedIn = {
    "usernameIsSignedIn": False,
    "passwordIsSignedIn": False,
}

loginDetails = {
    "username": "blank",
    "password": "blank",
}

def HTTPLoginAttempt():
    global loggedIn
    authAttemptUser = input("Enter username:   ")
    if authAttemptUser != loginDetails["username"]:
        authAttempts["usernameAuthAttempt"] += 1
        if authAttempts["usernameAuthAttempt"] >= rateLimit:
            print("Locked Out")
            sys.exit()
        return
    authAttemptPass = input("Enter a password:   ")

    if authAttemptPass != loginDetails["password"]:
        authAttempts["passwordAuthAttempt"] += 1
    elif authAttemptPass == loginDetails["password"]:
        loggedIn = True
        print("Successfully Logged in")
        return

    if authAttempts["passwordAuthAttempt"] >= rateLimit:
        print("Locked Out")
        sys.exit()

print("####################################################################")
print("######|                                                      |######")
print("######|              User Auth API - v1.0.0                  |######")
print("######|                                                      |######")
print("####################################################################")
print()
print()

while loggedIn == False:
        HTTPLoginAttempt()
