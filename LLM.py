import streamlit as st
import requests
import json
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

API_BASE_URL = "http://127.0.0.1:8000/api/v1"

def get_patient_info(patient_id):
    response = requests.get(f"{API_BASE_URL}/patients/{patient_id}")
    return response.json()

def get_patient_visits(patient_id):
    response = requests.get(f"{API_BASE_URL}/patients/{patient_id}/history")
    data = response.json()
    return data.get("visits", [])

def get_medical_history(patient_id):
    response = requests.get(f"{API_BASE_URL}/patients/{patient_id}/history")
    return response.json()

def search_patients_by_name(name):
    response = requests.get(f"{API_BASE_URL}/patients/search", params={"name":name})
    return response.json()

def format_patient_data(patient):
    if isinstance(patient, list):
        return "\n\n".join([format_patient_data(p) for p in patient])
    
    formatted = f"""
- **ID**: {patient.get('patient_id', 'N/A')}
- **Medical ID**: {patient.get('medical_id', 'N/A')}
- **Name**: {patient.get('first_name', '')} {patient.get('last_name', '')}
- **Date of Birth**: {patient.get('date_of_birth', 'N/A')}
- **Gender**: {patient.get('gender', 'N/A')}
- **Contact**: {patient.get('phone_number', 'N/A')}
- **Email**: {patient.get('email', 'N/A')}
- **Address**: {patient.get('address', 'N/A')}
"""
    return formatted

def format_visit_data(visits):
    if not visits:
        return "No visits found"
    
    formatted = "### Visit History\n"
    for visit in visits:
        formatted += f"""
### Visit on {visit.get('visit_date', 'N/A')}
- **Doctor ID**: {visit.get('doctor_id', 'N/A')}
- **Symptoms**: {visit.get('symptoms', 'N/A')}
- **Diagnosis**: {visit.get('diagnosis', 'N/A')}
- **Notes**: {visit.get('notes', 'N/A')}
"""
    return formatted
    
def format_medical_history(history):
    if not history:
        return "No medical history found"
    formatted = format_patient_data(history)
    if 'visits' in history:
        formatted += "\n" + format_visit_data(history['visits'])
    return formatted

available_functions = {
    "get_patient_info": get_patient_info,
    "get_patient_visits": get_patient_visits,
    "get_medical_history": get_medical_history,
    "search_patients_by_name": search_patients_by_name
}

def format_function_response(function_name, response):
    if function_name == "get_patient_info":
        return format_patient_data(response)
    elif function_name == "get_patient_visits":
        return format_visit_data(response)
    elif function_name == "get_medical_history":
        return format_medical_history(response)
    elif function_name == "search_patients_by_name":
        return format_patient_data(response)
    return json.dumps(response, indent=2)

st.title("EMR System Chat Interface")
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What would you like to know about the patient?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that helps query patient information from an EMR system. Use the available functions to get information."},
            *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
        ],
        functions=[
            {
                "name": "get_patient_info",
                "description": "Get basis information about a patient using their ID",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "patient_id": {
                            "type": "string",
                            "description": "The ID of the patient" 
                        }
                    },
                    "required": ["patient_id"]
                }
            },
            {
                "name": "get_patient_visits",
                "description": "Get all visists for a patient using their ID",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "patient_id": {
                            "type": "string",
                            "description": "The ID of the patient" 
                        }
                    },
                    "required": ["patient_id"]
                }
            },
            {
                "name": "get_medical_history",
                "description": "Get medical history for a patient using their ID",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "patient_id": {
                            "type": "string",
                            "description": "The ID of the patient" 
                        }
                    },
                    "required": ["patient_id"]
                }
            },
            {
                "name": "search_patients_by_name",
                "description": "Search for patients by their name",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {
                            "type": "string",
                            "description": "The name of the patient to search for"
                        }
                    },
                    "required": ["name"]
                }
            }
        ]
    )

    response_message = response.choices[0].message
    if response_message.function_call:
        function_name = response_message.function_call.name
        function_args = json.loads(response_message.function_call.arguments)

        function_response = available_functions[function_name](**function_args)

        formatted_response = format_function_response(function_name, function_response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": formatted_response
        })

        with st.chat_message("assistant"):
            st.markdown(formatted_response)
    else:
        st.session_state.messages.append({
            "role": "assistant",
            "content": response_message.content
        })

        with st.chat_message("assistant"):
            st.markdown(response_message.content)
