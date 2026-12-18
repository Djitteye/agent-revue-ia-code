import os
from github import Github
from google import genai
from prompts import SYSTEM_PROMPT

SUPPORTED_EXTENSIONS = ('.py', '.java', '.c', '.cpp', '.h', '.js', '.ts')

def main():
    github_token = os.getenv("GITHUB_TOKEN")
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    repo_name = os.getenv("GITHUB_REPOSITORY")
    pr_number = int(os.getenv("PR_NUMBER"))

    g = Github(github_token)
    repo = g.get_repo(repo_name)
    pr = repo.get_pull(pr_number)

    files_changed = pr.get_files()
    diff_content = ""
    has_test_files = False

    for file in files_changed:
        if "test" in file.filename.lower():
            has_test_files = True
        if file.filename.endswith(SUPPORTED_EXTENSIONS) and file.patch:
            diff_content += f"\n--- Fichier : {file.filename} ---\n{file.patch}\n"

    if not diff_content:
        print("Aucun fichier cible modifié dans cette PR.")
        return

    client = genai.Client(api_key=gemini_api_key)
    user_message = (
        f"Fichiers de tests modifiés dans la PR : {has_test_files}\n\n"
        f"Voici le diff à analyser :\n{diff_content}"
    )
    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[SYSTEM_PROMPT, user_message]
    )

    review_comment = f"## 🤖 Rapport de Revue Automatique (Gemini)\n\n{response.text}"
    pr.create_issue_comment(review_comment)
    print("Revue publiée avec succès !")

if __name__ == "__main__":
    main()
