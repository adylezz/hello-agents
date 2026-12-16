import asyncio

from google.genai import errors

from data_agent import run_data_agent
from report_agent import run_report_agent


async def main():

    print("=" * 50)
    print("HELLO, AGENTS!")
    print("Multi-Agent Data Analysis Assistant")
    print("=" * 50)

    user_request = input("\nYou: ")

    try:

        print("\n[ORCHESTRATOR] Delegating analysis...")

        analysis = await run_data_agent(user_request)

        if analysis["status"] != "complete":

            print("\n[ORCHESTRATOR] Analysis incomplete.")
            print(analysis["findings"])
            return

        print("\n[ORCHESTRATOR] Analysis completed.")

        print("\n[ORCHESTRATOR] Delegating report writing...")

        report = await run_report_agent(
            user_request=user_request,
            analysis=analysis
        )

        print("\n" + "=" * 50)
        print("FINAL BUSINESS REPORT")
        print("=" * 50)

        print(report)

    except errors.APIError as error:

        if error.code == 429:

            print("\nAPI quota exceeded.")

        elif error.code == 503:

            print("\nModel temporarily unavailable.")

        else:

            print(f"\nAPI error: {error}")


if __name__ == "__main__":
    asyncio.run(main())