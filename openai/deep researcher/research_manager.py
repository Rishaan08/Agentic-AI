from agents import Runner, trace, gen_trace_id
from search_agent import search_agent
from planner_agent import planner_agent
from writer_agent import writer_agent
from email_agent import send_email
import asyncio

class ResearchManager:

    async def run(self, query: str):
        """ Run the deep research process, yielding the status updates and the final report"""
        trace_id = gen_trace_id()
        with trace("Research trace", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/traces/{trace_id}")
            yield f"View trace: https://platform.openai.com/traces/{trace_id}"
            print("Starting research...")
            search_plan = await self.plan_searches(query)
            yield "Searches planned, starting to search..."
            search_results = await self.perform_searches(search_plan)
            yield "Searches complete, writing report..."
            report = await self.write_report(query, search_results)
            yield "Report written, sending email..."
            await send_email(report)
            yield "Email sent, research complete"
            yield report["markdown_report"]

    async def plan_searches(self, query: str) -> dict:
        """ Plan the searches to perform for the query """
        print("Planning searches...")
        result = await Runner.run(
            planner_agent,
            f"Query: {query}",
        )
        text = result.final_output

        queries = []
        reasons = []
        for line in text.strip().split("\n"):
            if "QUERY:" in line and "REASON:" in line:
                q = line.split("QUERY:")[1].split("|")[0].strip()
                r = line.split("REASON:")[1].strip()
                queries.append(q)
                reasons.append(r)

        print(f"Will perform {len(queries)} searches")
        return {"queries": queries, "reasons": reasons}

    async def perform_searches(self, search_plan: dict) -> list[str]:
        """ Call search() for each item in the search plan """
        print("Searching...")
        tasks = [
            asyncio.create_task(self.search(query, reason))
            for query, reason in zip(search_plan["queries"], search_plan["reasons"])
        ]
        results = await asyncio.gather(*tasks)
        print("Finished searching")
        return results

    async def search(self, query: str, reason: str) -> str:
        """ Use the search agent to run a web search for each item in the search plan """
        input = f"Search term: {query}\nReason for searching: {reason}"
        result = await Runner.run(search_agent, input)
        return result.final_output

    async def write_report(self, query: str, search_results: list[str]) -> dict:
        """ Use the writer agent to write a report based on the search results"""
        print("Thinking about report...")
        input = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(writer_agent, input)
        text = result.final_output

        summary = text.split("SUMMARY:")[1].split("REPORT:")[0].strip() if "SUMMARY:" in text else ""
        report_body = text.split("REPORT:")[1].split("\n- ")[0].strip() if "REPORT:" in text else text
        follow_ups = [line.strip("- ").strip() for line in text.split("\n") if line.strip().startswith("-")]

        print("Finished writing report")
        return {"short_summary": summary, "markdown_report": report_body, "follow_up_questions": follow_ups}