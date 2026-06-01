import re
import os

def extract_emails():
    source_file = "raw_text.txt"
    output_file = "extracted_emails.txt"

    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    if not os.path.exists(source_file):
        print(f"Error: '{source_file}' not found.")
        print("Please create it in this folder and add some text with emails to test.")
        return

    print(f"Scanning '{source_file}' for email addresses...")

    try:
        with open(source_file, "r") as file:
            text_content = file.read()

        emails = re.findall(email_pattern, text_content)

        unique_emails = list(set(emails))

        if not unique_emails:
            print("No email addresses were found in the text.")
            return

        print(f"Success! Found {len(unique_emails)} unique email(s).")
        print(f"Saving them to '{output_file}'...")

        with open(output_file, "w") as file:
            for email in unique_emails:
                file.write(email + "\n")

        print("Extraction complete. Check your folder for the new file!")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    extract_emails()