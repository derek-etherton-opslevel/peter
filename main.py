import marvin

from tools import git_branch, read_file, repo_files, run_cmd, write_file

# goal = """
# I want to enable dependabot for my repository. Could you read the documentation and enable it for me?
# """

# instructions = """
# I want to add a CODEOWNERS file to my repository. Could you generate a sample CODEOWNERS file for me and write it to the repository?
# Once the file is written, please commit the changes.
# """

instructions = """
I want to add some logging to my project. Could you add some logging to the project?

Try and work one file at a time, don't try to make large sweeping changes at once.
When you've decided what file to change

Upon completion, please commit the changes.
"""

def main():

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
            read_file,
            write_file
        ],
    )

    result = task.run()
    print(result)

if __name__ == "__main__":
    main()
