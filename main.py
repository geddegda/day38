import os
import requests, datetime

from google.auth.transport.requests import Request
from google.oauth2.service_account import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SERVICE_ACCOUNT_FILE ='./secret_google.json'
credentials = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)

service = build('sheets', 'v4', credentials=credentials)

sheet = service.spreadsheets()
sheet_id = os.environ['SHEET_ID']

#range ='A1:A3'
#sheet_read = sheet.values().get(spreadsheetId=sheet_id, range=range).execute()
#values = sheet_read.get('values', [])
#for item in values:
#    print(item)

ENDPOINT='/v1/nutrition/natural/exercise'
URL = f"https://app.100daysofpython.dev{ENDPOINT}"

exercise_input = []
go_on = 'true'

while go_on.lower() in ['true', '1', 't', 'y', 'yes', 'yeah', 'yup', 'certainly', 'uh-huh']:
	user_input = str(input("Tell me about your activity then:"))

	headers = {
		'x-app-id' : os.environ['APP_ID'],
		'x-app-key' : os.environ['APP_KEY'],
		'Content-Type': 'application/json',
		}

	payload = {
		'query': user_input,
		}

	r = requests.post(URL, json=payload, headers=headers)


	#print(r.text)
	#print(type(r.json()['exercises']))

	now = datetime.datetime.now()

	exercises = r.json()['exercises']
	for exercise in exercises:
	    exercise_input.append([now.strftime('%d/%m/%y'), now.strftime('%H:%M:%S'), exercise['duration_min'], exercise['name'], exercise['nf_calories']])
	print(exercise_input)   
	go_on = input("Shall we carry on? ")
	
body = {'values' : exercise_input}

sheet_write = sheet.values().update(spreadsheetId=sheet_id, range='A1', valueInputOption='RAW',body=body).execute()	    
    
#print('-----')
#print(exercises)
#print('-----')
#print(exercise_input)
