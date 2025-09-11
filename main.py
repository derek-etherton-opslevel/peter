import marvin

from tools import (
    git_ls_files,
    inform_user,
    read_file,
    run_cmd,
    silver_searcher,
    write_file,
)

# goal = """
# I want to enable dependabot for my repository. Could you read the documentation and enable it for me?
# """

# instructions = """
# I want to add a CODEOWNERS file to my repository. Could you generate a sample CODEOWNERS file for me and write it to the repository?
# Once the file is written, please commit the changes.
# """

instructions = """
Please add verbose comments to the entire codebase.

First take time generating a plan, then execute the plan.

If you are required to make changes across multiple files, break those tasks out into smaller steps.
If you look for a file, and the file does not exist, skip the task.
If you are asked to search for a file, use the silver searcher to search the repository.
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
        plan=True,
        tools=[
            run_cmd,
            git_ls_files,
            read_file,
            write_file,
            inform_user,
            silver_searcher,
        ],
    )

    result = task.run()
    print(result)

if __name__ == "__main__":
    main()
