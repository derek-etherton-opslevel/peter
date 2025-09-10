import marvin

from tools import aider_edit, git_branch, repo_files, run_cmd
import logging

# goal = """
# I want to enable dependabot for my repository. Could you read the documentation and enable it for me?
# """

# instructions = """
# I want to add a CODEOWNERS file to my repository. Could you generate a sample CODEOWNERS file for me and write it to the repository?
# Once the file is written, please commit the changes.
# """

instructions = """
I want to add some logging to my project. Could you add some logging to the project?
Upon completion, please commit the changes.
"""

def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', filename='app.log', filemode='a')
    logging.info("Starting main function")

    agent = marvin.Agent(
        name = "Senior Software Engineer",
        description="You are a senior software engineer with a deep understanding of the codebase and the ability to refactor code.",
        # model="anthropic:claude-4-sonnet"
    )

    task = marvin.Task(
        instructions=instructions,
        agents=[agent],
        # plan=True,
        tools=[
            run_cmd,
            repo_files,
            # git_branch,
            aider_edit
        ],
    )

    result = task.run()
    print(result)

if __name__ == "__main__":
    main()
