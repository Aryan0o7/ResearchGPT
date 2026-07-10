import requests
import os

BASE_URL = os.getenv(
    "BACKEND_URL",
    "https://researchgpt-production-b6f2.up.railway.app/"
)


class API:

    def upload_pdf(self, file):
        try:
            files = {
                "file": (
                    file.name,
                    file,
                    "application/pdf"
                )
            }

            response = requests.post(
                f"{BASE_URL}/upload/",
                files=files,
                timeout=60
            )
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            raise Exception("Cannot connect to backend server. Make sure it's running on port 8000.")
        except requests.exceptions.Timeout:
            raise Exception("Upload timed out. Please try again.")
        except requests.exceptions.HTTPError as e:
            error_msg = response.json().get("detail", str(e)) if response.text else str(e)
            raise Exception(f"Upload error: {error_msg}")
        except Exception as e:
            raise Exception(f"Upload failed: {str(e)}")

    def chat(self, thread_id, question):
        try:
            response = requests.post(
                f"{BASE_URL}/chat/",
                json={
                    "thread_id": thread_id,
                    "question": question
                },
                timeout=120
            )
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            raise Exception("Cannot connect to backend server. Make sure it's running on port 8000.")
        except requests.exceptions.Timeout:
            raise Exception("Chat request timed out. Please try again.")
        except requests.exceptions.HTTPError as e:
            error_msg = response.json().get("detail", str(e)) if response.text else str(e)
            raise Exception(f"Chat error: {error_msg}")
        except Exception as e:
            raise Exception(f"Chat failed: {str(e)}")

    def clear_chat(self, thread_id):
        try:
            response = requests.delete(
                f"{BASE_URL}/chat/clear/{thread_id}",
                timeout=10
            )
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            raise Exception("Cannot connect to backend server. Make sure it's running on port 8000.")
        except requests.exceptions.HTTPError as e:
            error_msg = response.json().get("detail", str(e)) if response.text else str(e)
            raise Exception(f"Clear chat error: {error_msg}")
        except Exception as e:
            raise Exception(f"Clear chat failed: {str(e)}")


api = API()
