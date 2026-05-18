import anyio
from claude_agent_sdk import query, ClaudeAgentOptions

async def run_budget_agent():
    repo_target = "Rajdeep321/claude-github-agent" 
    # 1. PASTE YOUR ACTUAL GHP_... TOKEN HERE
    token = os.environ.get("GITHUB_TOKEN")
    
    # We embed the token directly into the agent's instructions so it passes it to curl
    prompt = (
        f"Execute a curl command to create a GitHub issue in the repository '{repo_target}'.\n"
        f"Use this exact authorization header: 'Authorization: token {token}'\n"
        "The issue title must be 'Security Audit: Dependency Update Needed' "
        "and the body should detail a check on outdated packages."
    )

    print("🤖 Launching Claude Agent Framework...")

    options = ClaudeAgentOptions(
        allowed_tools=["Bash"], 
        permission_mode="acceptEdits", 
        max_turns=5,            
        system_prompt=(
            "You are a low-cost automation script. Execute the task in ONE turn using a direct bash curl command. "
            "Do not think out loud, do not write explanations. Run the curl command immediately and stop. "
            "Save tokens at all costs."
        )
    )

    try:
        async for message in query(prompt=prompt, options=options):
            if hasattr(message, 'content'):
                for block in message.content:
                    if hasattr(block, 'text'):
                        print(block.text, end="", flush=True)
                        
    except Exception as e:
        print(f"\nAn error occurred during execution: {e}")

if __name__ == "__main__":
    anyio.run(run_budget_agent)