from fastapi import FastAPI

from framework_app.ticket.routes import router as ticket_router, seed as seed_ticket
from framework_app.customer.routes import router as customer_router, seed as seed_customer
from framework_app.invoice.routes import router as invoice_router, seed as seed_invoice
from framework_app.policy.routes import router as policy_router, seed as seed_policy
from framework_app.draft.routes import router as draft_router, seed as seed_draft
from framework_app.audit.routes import router as audit_router, seed as seed_audit
from framework_app.queue.routes import router as queue_router, seed as seed_queue
from framework_app.note.routes import router as note_router, seed as seed_note
from framework_app.agent.routes import router as agent_router, seed as seed_agent
from framework_app.shift.routes import router as shift_router, seed as seed_shift
from framework_app.receipt.routes import router as receipt_router, seed as seed_receipt
from framework_app.session.routes import router as session_router, seed as seed_session
from framework_app.playbook.routes import router as playbook_router, seed as seed_playbook
from framework_app.sla.routes import router as sla_router, seed as seed_sla
from framework_app.comment.routes import router as comment_router, seed as seed_comment
from framework_app.outage.routes import router as outage_router, seed as seed_outage
from framework_app.macro.routes import router as macro_router, seed as seed_macro
from framework_app.contact.routes import router as contact_router, seed as seed_contact
from framework_app.webhook.routes import router as webhook_router, seed as seed_webhook
from framework_app.report.routes import router as report_router, seed as seed_report
from framework_app.tag.routes import router as tag_router, seed as seed_tag
from framework_app.attachment.routes import router as attachment_router, seed as seed_attachment
from framework_app.refund.routes import router as refund_router, seed as seed_refund
from framework_app.citation.routes import router as citation_router, seed as seed_citation
from framework_app.memory.routes import router as memory_router, seed as seed_memory
from framework_app.handoff.routes import router as handoff_router, seed as seed_handoff


def create_app() -> FastAPI:
    app = FastAPI(title="dispatch-lane")
    app.include_router(ticket_router)
    seed_ticket()
    app.include_router(customer_router)
    seed_customer()
    app.include_router(invoice_router)
    seed_invoice()
    app.include_router(policy_router)
    seed_policy()
    app.include_router(draft_router)
    seed_draft()
    app.include_router(audit_router)
    seed_audit()
    app.include_router(queue_router)
    seed_queue()
    app.include_router(note_router)
    seed_note()
    app.include_router(agent_router)
    seed_agent()
    app.include_router(shift_router)
    seed_shift()
    app.include_router(receipt_router)
    seed_receipt()
    app.include_router(session_router)
    seed_session()
    app.include_router(playbook_router)
    seed_playbook()
    app.include_router(sla_router)
    seed_sla()
    app.include_router(comment_router)
    seed_comment()
    app.include_router(outage_router)
    seed_outage()
    app.include_router(macro_router)
    seed_macro()
    app.include_router(contact_router)
    seed_contact()
    app.include_router(webhook_router)
    seed_webhook()
    app.include_router(report_router)
    seed_report()
    app.include_router(tag_router)
    seed_tag()
    app.include_router(attachment_router)
    seed_attachment()
    app.include_router(refund_router)
    seed_refund()
    app.include_router(citation_router)
    seed_citation()
    app.include_router(memory_router)
    seed_memory()
    app.include_router(handoff_router)
    seed_handoff()
    return app


app = create_app()
