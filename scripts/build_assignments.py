"""Fill ID, name and reference answers into Lab and Quiz templates, output to docs."""
import copy
from pathlib import Path

from docx import Document
from docx.shared import Pt
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = ROOT.parent
OUT_DIR = ROOT / "docs"

ID = "NUIST 202583890010 / SETU 20119455"
NAME = "Huang Yufan"
FONT = "Times New Roman"


def fill_id_name(doc: Document) -> None:
    for para in doc.paragraphs:
        text = para.text.strip()
        if text.startswith("ID:"):
            run = para.add_run(" " + ID)
            run.font.name = FONT
            run.font.size = Pt(12)
        elif text.startswith("Name:"):
            run = para.add_run(" " + NAME)
            run.font.name = FONT
            run.font.size = Pt(12)


def _new_paragraph_after(para: Paragraph) -> Paragraph:
    new_p = copy.deepcopy(para._p)
    for run in new_p.findall("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}r"):
        new_p.remove(run)
    # Answers must not inherit the question's auto-numbering. Deep-copying a
    # numbered question and leaving w:numPr in place makes Word continue the
    # same list, so answers get numbers interleaved with the questions.
    pPr = new_p.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pPr")
    if pPr is not None:
        numPr = pPr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}numPr")
        if numPr is not None:
            pPr.remove(numPr)
    para._p.addnext(new_p)
    return Paragraph(new_p, para._parent)


def insert_answers(para: Paragraph, lines: list[str]) -> None:
    anchor = para
    for line in lines:
        new_para = _new_paragraph_after(anchor)
        run = new_para.add_run(line)
        run.font.name = FONT
        run.font.size = Pt(12)
        anchor = new_para


def find_paragraph(doc: Document, start: str) -> Paragraph:
    matches = [p for p in doc.paragraphs if p.text.strip().startswith(start)]
    if not matches:
        raise ValueError(f"paragraph not found: {start}")
    return matches[0]


def build_lab() -> None:
    doc = Document(TEMPLATE_DIR / "Lab.docx")
    fill_id_name(doc)

    epic_req = [p for p in doc.paragraphs
                if p.text.strip().startswith("Give the epics")]
    insert_answers(epic_req[0], [
        "Epic 1: Improve the online booking system.",
        "US 1.1: As a customer, I want to book a table online, so that I can reserve a seat without calling the restaurant.",
        "Tasks: design the booking form, check table availability, send booking confirmation.",
        "US 1.2: As a manager, I want to view and manage reservations, so that I can organize seating each day.",
        "Tasks: build the reservation list, add cancel and rebook actions, send customer reminders.",
        "Epic 2: Improve interpersonal communication.",
        "US 2.1: As a waiter, I want clear communication with the kitchen, so that orders are passed on without delay.",
        "Tasks: set up the order handover process, brief staff on communication rules.",
        "US 2.2: As a manager, I want to train staff in customer service, so that service quality improves.",
        "Tasks: prepare training material, run the staff training session.",
        "Epic 3: Improve the food ordering process.",
        "US 3.1: As a customer, I want to place my order quickly, so that I do not wait to be served.",
        "Tasks: design the menu order flow, add the order confirmation step.",
        "US 3.2: As a cashier, I want a clear order and payment record, so that billing is accurate.",
        "Tasks: link the order list to the payment record, reconcile daily orders.",
        "Epic 4: Improve kitchen management services.",
        "US 4.1: As a chef, I want to track dish preparation status, so that kitchen work stays organized.",
        "Tasks: define preparation stages, build the status board.",
        "US 4.2: As a manager, I want new kitchen technology, so that production efficiency rises.",
        "Tasks: review available tools, install and test the selected equipment.",
    ])

    insert_answers(epic_req[1], [
        "Epic 1: Reduce time to market.",
        "US 1.1: As a product manager, I want shorter development cycles, so that new models reach customers earlier.",
        "Tasks: streamline the design handover, reuse existing components, track cycle time per stage.",
        "US 1.2: As an engineer, I want parallel work packages, so that design and testing do not block each other.",
        "Tasks: split work into parallel tasks, align milestone dates.",
        "Epic 2: Increase customer satisfaction.",
        "US 2.1: As a customer, I want a reliable and well designed car, so that I am satisfied with my purchase.",
        "Tasks: collect feedback, fix reported defects, review quality before release.",
        "US 2.2: As a sales representative, I want clear product information, so that I can answer customer questions.",
        "Tasks: compile the feature list, update the customer FAQ.",
        "Epic 3: Improve collaboration between design, engineering and stakeholders.",
        "US 3.1: As a designer, I want shared requirements with engineers, so that design intent is kept through production.",
        "Tasks: hold joint review meetings, keep a shared requirements document.",
        "US 3.2: As a stakeholder, I want regular progress updates, so that I can steer the project.",
        "Tasks: set up the review cadence, share status reports.",
    ])

    insert_answers(find_paragraph(doc, "Give product backlog"), [
        "US-01 Book browsing. As a customer, I want to search books by title, so that I can find the book I need.",
        "US-02 Book details. As a customer, I want to view book details, so that I can check the description and price before buying.",
        "US-03 Shopping cart. As a customer, I want to add multiple books to a cart, so that I can purchase several books in one order.",
        "US-04 Checkout. As a customer, I want to purchase the books in my cart, so that I can complete the order.",
        "US-05 Account registration. As a customer, I want to register an account, so that I can save my profile and order history.",
        "US-06 Book management. As an admin, I want to add new books, so that the catalog stays up to date.",
        "US-07 Book removal. As an admin, I want to delete old books, so that the catalog only shows available titles.",
    ])

    insert_answers(find_paragraph(doc, "Give sprint backlog"), [
        "Sprint Goal: Deliver working book search and book detail pages for the online Book Sail system.",
        "Selected Product Backlog Items: US-01 search by title, US-02 view book details.",
        "Tasks: set up the project structure and book data model.",
        "Tasks: implement the book list page.",
        "Tasks: implement the title search filter.",
        "Tasks: implement the book detail page.",
        "Tasks: connect the detail page to list navigation.",
        "Tasks: test the search and detail flow.",
        "Tasks: prepare the sprint review demo.",
    ])

    doc.save(OUT_DIR / "Lab.docx")
    print("saved docs/Lab.docx")


def build_quiz() -> None:
    doc = Document(TEMPLATE_DIR / "Quiz.docx")
    fill_id_name(doc)

    insert_answers(find_paragraph(doc, "What did dissatisfaction"), [
        "Dissatisfaction with the heavy overheads of early plan-driven design methods led to the creation of agile software development. Agile aims to deliver working software in short iterations and to respond to change quickly.",
    ])

    insert_answers(find_paragraph(doc, "What is now often"), [
        "Rapid development and delivery is now often the most important requirement for software systems, because businesses operate in a fast changing environment and software has to evolve quickly.",
    ])

    insert_answers(find_paragraph(doc, "List the Agile Manifesto"), [
        "Individuals and interactions over processes and tools.",
        "Working software over comprehensive documentation.",
        "Customer collaboration over contract negotiation.",
        "Responding to change over following a plan.",
    ])

    insert_answers(find_paragraph(doc, "List 12 Principles"), [
        "1. Customer satisfaction by early and continuous delivery of valuable software.",
        "2. Welcome changing requirements, even in late development.",
        "3. Deliver working software frequently, in weeks rather than months.",
        "4. Close, daily cooperation between business people and developers.",
        "5. Projects are built around motivated individuals, who should be trusted.",
        "6. Face-to-face conversation is the best form of communication.",
        "7. Working software is the primary measure of progress.",
        "8. Sustainable development, able to maintain a constant pace.",
        "9. Continuous attention to technical excellence and good design.",
        "10. Simplicity, the art of maximizing the amount of work not done, is essential.",
        "11. Best architectures, requirements and designs emerge from self-organizing teams.",
        "12. The team reflects regularly on how to become more effective and adjusts accordingly.",
    ])

    insert_answers(find_paragraph(doc, "What is the relationship"), [
        "Agile is a guiding philosophy and set of values that says what the right thing to do is, but it does not prescribe a specific method. XP and Scrum are lightweight frameworks built on agile principles. XP focuses on engineering practices, while Scrum focuses on managing the flow of work.",
    ])

    insert_answers(find_paragraph(doc, "A The skills"), [
        "A refers to the People not process principle. The skills of the development team are recognized and exploited, and members develop their own ways of working without prescriptive processes.",
    ])
    insert_answers(find_paragraph(doc, "B The software"), [
        "B refers to the Incremental delivery principle. The software is developed in increments, with the customer specifying the requirements to be included in each increment.",
    ])
    insert_answers(find_paragraph(doc, "C Focus"), [
        "C refers to the Maintain simplicity principle. Simplicity is kept in both the software and the development process, and complexity is actively eliminated wherever possible.",
    ])
    insert_answers(find_paragraph(doc, "D Expect"), [
        "D refers to the Embrace change principle. The system requirements are expected to change, and the system is designed to accommodate those changes.",
    ])

    insert_answers(find_paragraph(doc, "Solution:"), [
        "A plan-driven approach fixes requirements, plans and architecture up front, then follows a sequential process and heavy documentation, with change controlled through formal procedures. Agile works in short iterations and increments, welcomes change, collaborates closely with the customer, and uses working software as the main measure of progress.",
    ])
    insert_answers(find_paragraph(doc, "Do ALL projects"), [
        "Yes. Every project needs some planning for scope, resources and schedule. Every project also needs some adaptation because problems, priorities and understanding will change. Most real projects sit between the two ends.",
    ])
    insert_answers(find_paragraph(doc, "Which type of development"), [
        "Agile development is best suited to small team sizes, because direct communication and short feedback loops work well with few people.",
    ])
    insert_answers(find_paragraph(doc, "Which system is preferred"), [
        "An Agile system is preferred when rapid feedback from the client is required, because working software is delivered frequently and business people cooperate with developers daily.",
    ])

    insert_answers(find_paragraph(doc, "What constitutes the theoretical"), [
        "The theoretical foundation of Scrum is transparency, inspection and adaptation. Work and process must be visible, artifacts and progress are inspected frequently, and the process or product is adjusted as soon as a problem is found.",
    ])
    insert_answers(find_paragraph(doc, "What are the three roles"), [
        "Product Owner. Responsible for maximizing the value of the product and managing the Product Backlog, including ordering items and communicating the Product Goal.",
        "Scrum Master. Responsible for establishing Scrum, coaching the team and helping the team improve its effectiveness within the Scrum framework.",
        "Developers. Responsible for creating a usable Increment each Sprint, planning the Sprint Backlog, holding quality to the Definition of Done and holding each other accountable.",
    ])
    insert_answers(find_paragraph(doc, "What are the events"), [
        "The Scrum events are Sprint Planning, Daily Scrum, Sprint Review and Sprint Retrospective. The Sprint itself is the container that holds these events.",
    ])
    insert_answers(find_paragraph(doc, "Through which three events"), [
        "Inspection and adaptation take place in the Daily Scrum, the Sprint Review and the Sprint Retrospective.",
    ])
    insert_answers(find_paragraph(doc, "What are the main artifacts"), [
        "Product Backlog. An ordered list of all items needed for the product, and the single source of work for the team. Its commitment is the Product Goal.",
        "Sprint Backlog. The Sprint Goal, the selected Product Backlog items and the actionable plan for delivering the Increment. Its commitment is the Sprint Goal.",
        "Increment. A concrete stepping stone toward the Product Goal, additive to prior Increments and verified to the Definition of Done.",
    ])
    insert_answers(find_paragraph(doc, "What kind of process"), [
        "Scrum is a lightweight, iterative and incremental framework for generating value through adaptive solutions to complex problems.",
    ])

    insert_answers(find_paragraph(doc, "Create a user story for a system to allow Registered"), [
        "As a registered user, I want to receive product updates from the website, so that I can stay informed about new products and changes.",
    ])
    insert_answers(find_paragraph(doc, "Create a user story for a system to allow a System"), [
        "As a system administrator, I want to prevent unauthorized logins from past employees, so that the account system remains secure.",
    ])

    doc.save(OUT_DIR / "Quiz.docx")
    print("saved docs/Quiz.docx")


if __name__ == "__main__":
    build_lab()
    build_quiz()
