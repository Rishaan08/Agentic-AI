import resend
from agents import Agent, Runner
from model_config import groq_model

async def send_email(report: dict):
    """Generate a subject line via LLM, then send directly via Resend."""
    print("Writing Email....")

    subject_agent = Agent(
        name="Subject Writer",
        instructions="Write a short, compelling email subject line based on this summary. Reply with ONLY the subject line, nothing else.",
        model=groq_model,
    )
    subject_result = await Runner.run(subject_agent, report["short_summary"])
    subject = subject_result.final_output.strip()

    html_body = f"<html><body>{report['markdown_report'].replace(chr(10)+chr(10), '<br><br>').replace(chr(10), '<br>')}</body></html>"

    response = resend.Emails.send({
        "from": "onboarding@resend.dev",
        "to": "try181717@gmail.com",
        "subject": subject,
        "html": html_body,
    })

    print("Email sent")
    return report